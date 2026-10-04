# Copie — Épreuve d'informatique

Concours CCINP (épreuve mutualisée avec e3a-Polytech), session 2026 — filière PSI
Autour de l'astro-informatique — durée 3 heures, code sujet PSI5IN

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue
à l'automne 2026). Ce document a donc été rédigé à partir du seul énoncé et du programme officiel
d'informatique du tronc commun des filières MP, PC, PSI, PT (arrêté de 2021). C'est une copie IA,
pas un corrigé du jury : les blocs « Commentaire du correcteur » signalent des pièges intrinsèques
aux questions, jamais des statistiques ou des remarques attribuées à un jury.

**Thème et fil directeur.** Le sujet parcourt la chaîne de traitement des données du Sloan Digital
Sky Survey : on part des octets bruts (photographies, spectres), on interroge le catalogue en SQL,
puis on applique deux algorithmes d'apprentissage du programme — les $k$-moyennes (non supervisé)
pour regrouper trois millions de spectres de galaxies, les $k$ plus proches voisins (supervisé) pour
attribuer un type spectral aux étoiles — et l'on termine par de la théorie des graphes : un arbre
couvrant de poids minimal, construit par l'algorithme de Prim, révèle la structure filamentaire de
l'Univers à grande échelle.
Le fil directeur est celui de la réduction de dimension par le voisinage : à chaque partie, la
structure cherchée (un groupe, une classe, un filament) est reconstituée en ne regardant que qui est
proche de qui, pour une distance qu'on choisit à chaque fois explicitement — distance quadratique
moyenne entre spectres en parties II et III, carré de la distance euclidienne entre galaxies en partie
IV.

**Note de lecture.** Les quatre parties sont, comme l'annonce l'énoncé, totalement indépendantes :
rien de la partie IV ne suppose la partie I. La progression naturelle n'est donc pas l'ordre des numéros
mais l'ordre des difficultés :
— les questions de cours pur (Q6, Q15, Q22 pour sa définition) et les questions de lecture de code
(Q17, Q18, Q19) se traitent sans calcul;
— les questions de programmation courtes (Q7, Q8, Q9, Q12, Q25, Q26, Q27, Q31) tiennent chacune
en une dizaine de lignes;
— les trois questions structurantes, qui demandent d'assembler des briques déjà écrites, sont Q13
( $k$-moyennes complètes), Q14 (boucle externe de découpe) et Q33;
— les questions de validation et d'analyse — invariant en Q10, complexités en Q11 et Q30, variant
en Q29 — sont exactement celles que le programme désigne sous le nom d'outils de validation et
se rédigent en quelques lignes chacune, à condition d'énoncer la propriété avant de la commenter.
Deux consignes de l'énoncé pèsent sur toute la copie et sont respectées ici : les fonctions préimplémentées qui trivialiseraient une question ( min, max, .sort(), sorted, in sur une liste) sont proscrites
sauf mention contraire, et « la réponse ne doit pas se limiter à la rédaction de l'algorithme sans explication ». Chaque fonction est donc accompagnée de sa spécification et, quand c'est utile, de son
coût.

## Partie I — Interrogation d'une base de données astronomiques
### Q1

**Stratégie.** Coder $v$ valeurs distinctes demande $\lceil log_{2} v\rceil$ bits; ici $v = 256 = 2^{8}$. La taille de l'image
s'obtient ensuite en multipliant le nombre de pixels par la taille d'un pixel.

**Rédaction.** Un pixel prend $256$ valeurs entières, de $0$ à $255$. Comme $256 = 2^{8}$, il faut et il suffit
de
$8$ bits

pour coder la valeur d'un pixel : $7$ bits ne coderaient que $2^{7} = 128$ valeurs, $8$ bits en codent exactement
$256$. Un pixel occupe donc exactement un octet.
Une photographie comporte $2048 \times 1489$ pixels, soit

$2048 \times 1489 = 3049472$ pixels$,$

donc $3049472$ octets, c'est-à-dire $3,049 \times 10^{6}$ octets. Arrondi au mégaoctet près :

taille d'une photographie $\approx 3$ Mo$.$

**Commentaire du correcteur.** Le détail du calcul $2048 \times 1489$ se fait sans calculatrice en décomposant $2048 \times 1489 = 2000 \times 1489 + 48 \times 1489 = 2978000 + 71472$. Deux pièges classiques.
D'abord confondre $2^{8} = 256$ valeurs et « $256$ bits » : c'est la valeur du pixel, pas sa taille. Ensuite le
mégaoctet : avec la convention informatique $1$ Mio $= 2^{20}$ octets on trouve $2,91$ Mio, avec la convention décimale $1$ Mo $= 10^{6}$ octets on trouve $3,05$ Mo; l'arrondi demandé donne $3$ dans les deux cas,
mais il faut dire laquelle des deux conventions on emploie plutôt que de laisser planer l'ambiguïté.
### Q2

**Stratégie.** On compte d'abord le nombre de points d'échantillonnage sur l'intervalle de longueurs
d'onde — c'est ici que se glisse l'erreur classique du « nombre d'intervalles au lieu du nombre de
bornes » — puis on multiplie par la taille d'un flottant.

**Rédaction.** Les longueurs d'onde vont de $380$ à $920$ nm par pas de $0,1$ nm. L'amplitude balayée
vaut $920 - 380 = 540$ nm, ce qui fait $540/0,1 = 5400$ pas, donc

$n = 5400 + 1 = 5401$ valeurs d'intensité

(les deux extrémités $380$ et $920$ étant mesurées). Chaque valeur est un flottant sur $64$ bits, soit $8$
octets. L'espace occupé vaut donc

$5401 \times 8 = 43208$ octets $= 43,208$ ko$,$

soit, arrondi au kilooctet près :

taille d'un spectre $\approx 43$ ko$.$

**Commentaire du correcteur.** L'énoncé précise « si on se contente de stocker les valeurs d'intensité » : c'est une invitation à ne pas stocker les longueurs d'onde, qui se retrouvent par $\lambda_{i} = 380+0,1i$;
les stocker doublerait la taille. Le décompte $5401$ et non $5400$ est le point technique de la question,
mais il ne change pas l'arrondi ( $43200$ octets donnent aussi $43$ ko) : il faut donc surtout justifier le décompte, c'est lui qui est évalué. Comparé à la question précédente, on retiendra l'ordre de grandeur :

un spectre est environ $70$ fois plus léger qu'une photographie, ce qui explique qu'on spectrographie
moins d'objets qu'on n'en photographie mais qu'on les conserve tous.

**SpecObj** (spectres)
**PhotoObj** (objets photographiés)
orabj:IDflo:atin—t, calsecfepnrsiimonaidreroite tabr(egmseteOtiOlblbejuIjdIrde $\rightarrow\rightarrow$ phooobtbjoIj)DIDSbpesetcOObbjjIIdd::iinntt, clef primaire

(photo déclenchantet)argetObjId : int
dec : float — déclinaison
class : str — 'STAR' ou 'GALAXY'
z : float — magnitude (bande infrarouge)
z : float — redshift

**Figure 1** – Schéma relationnel de la partie I. Les deux attributs `bestObjId` et `targetObjId` de
`SpecObj` sont deux clefs étrangères distinctes vers la même clef primaire `objID` de `PhotoObj` : c'est
cette double référence qui fait toute la difficulté des questions Q3 à Q5. Attention aussi aux deux
attributs homonymes `z`, qui désignent une magnitude d'un côté et un redshift de l'autre.
### Q3

**Stratégie.** « Compter parmi les spectres ceux dont la meilleure observation est celle qui a servi de
cible » se traduit littéralement : une seule table, un filtre d'égalité entre deux colonnes de la même
ligne, un agrégat `COUNT`. Aucune jointure n'est nécessaire — les deux identifiants comparés sont dans
`SpecObj`.

**Rédaction.**

`SELECT COUNT(*) AS nb_spectres`
`FROM SpecObj`
`WHERE bestObjId = targetObjId;`

La clause `WHERE` sélectionne les lignes de `SpecObj` pour lesquelles la meilleure photographie connue
de l'objet est précisément celle qui a déclenché l'observation spectrographique; `COUNT(*)` en renvoie
le nombre. $\square$

**Commentaire du correcteur.** Le réflexe à éviter est la jointure : beaucoup de candidats,
voyant deux identifiants d'objets photographiques, écrivent un `JOIN PhotoObj`, ce qui est inutile
ici et, si la jointure est mal écrite, fausse le décompte. Second point : `COUNT(*)` compte les lignes,
`COUNT(bestObjId)` compterait les valeurs non nulles de cet attribut — les deux coïncident ici, mais
il vaut mieux écrire ce que l'on veut dire. Le programme officiel autorise `COUNT` et le renommage
par `AS`; le nommage du résultat n'est pas exigé mais rend la requête lisible.
### Q4

**Stratégie.** On veut un décompte par objet photographique : c'est un `GROUP BY` sur l'identifiant de
`PhotoObj`, alimenté par une jointure sur `bestObjId`. Le filtre « au moins deux spectres » porte sur
l'agrégat, donc sur `HAVING` et non sur `WHERE`; l'ordre décroissant s'obtient par `ORDER BY ... DESC`.

**Rédaction.**
```
SELECT PhotoObj.objID, COUNT(*) AS nb_spectres
FROM PhotoObj JOIN SpecObj ON PhotoObj.objID = SpecObj.bestObjId
GROUP BY PhotoObj.objID
HAVING COUNT(*) >= 2
ORDER BY nb_spectres DESC;
```

Détail des clauses : la jointure interne apparie chaque spectre à l'objet photographique qui en constitue la meilleure image; le GROUP BY rassemble les lignes par objet photographique, et COUNT()
compte alors, dans chaque groupe, le nombre de spectres associés; `HAVING` élimine après agrégation
les objets qui n'ont qu'un seul spectre; `ORDER BY ... DESC` trie du plus spectrographié au moins
spectrographié. $\square$

**Commentaire du correcteur.** Trois pièges, tous sanctionnés parce qu'ils changent le résultat.
(i) Écrire `WHERE COUNT(*) >= 2` : la clause `WHERE` s'applique avant le regroupement, où l'agrégat
n'existe pas encore — c'est précisément la distinction `WHERE`/ `HAVING` du programme. (ii) Grouper
sur `SpecObj.bestObjId` plutôt que sur `PhotoObj.objID` : le résultat numérique est le même, mais
l'énoncé demande explicitement les identifiants « tels que stockés dans la table `PhotoObj` ». (iii)
Oublier le `DESC`, ou trier sur `objID`. Enfin, la jointure interne suffit : un objet photographique sans
aucun spectre est automatiquement écarté, ce qui est bien ce qu'on veut puisqu'on exige au moins
deux spectres.
### Q5

**Stratégie.** Il faut croiser les deux tables — la magnitude et les angles viennent de `PhotoObj`, la
classe et le redshift viennent de `SpecObj` — en passant par `bestObjId`, puisque l'énoncé impose «
la meilleure observation photographique associée à un spectre ». Les trois conditions se conjuguent
dans la clause `WHERE`. On prend garde à préfixer les deux attributs homonymes `z`.

**Rédaction.**
```
SELECT PhotoObj.objID, PhotoObj.ra, PhotoObj.dec, SpecObj.z
FROM PhotoObj JOIN SpecObj ON PhotoObj.objID = SpecObj.bestObjId
WHERE SpecObj.class = 'GALAXY'
AND PhotoObj.z < 17
AND PhotoObj.ra >= 100
AND PhotoObj.ra <= 250;
```
Le `SELECT` renvoie bien les quatre colonnes demandées : l'identifiant, les deux angles de pointage
(issus de la meilleure photographie) et le redshift (issu du spectre, seul endroit où il est mesuré).
La condition `SpecObj.class = 'GALAXY'` ne retient que les galaxies, `PhotoObj.z < 17` est bien la
contrainte sur la magnitude absolue infrarouge et non sur le redshift, et l'encadrement de `ra` traduit
les bornes $100^{\circ}$ et $250^{\circ}$. $\square$

**Remarque.** Un objet photographique associé à plusieurs spectres produit une ligne par spectre.
C'est le comportement souhaitable ici, puisque le redshift demandé est un attribut du spectre : deux
spectres du même objet peuvent donner deux valeurs. Si l'on voulait une ligne par galaxie, il faudrait
choisir un spectre, ce que l'énoncé ne précise pas.

**Commentaire du correcteur.** La question est un test de lecture attentive de l'énoncé : les deux
tables possèdent un attribut nommé `z`, et l'énoncé prend soin d'écrire « à ne surtout pas confondre
avec `PhotoObj.z` qui est une luminosité ». Écrire `WHERE z < 17` sans préfixe est doublement fautif
— ambigu pour le moteur, et faux dans l'intention si le moteur choisit le redshift. Deuxième piège :
joindre sur `targetObjId` au lieu de `bestObjId`, alors que l'énoncé impose la meilleure observation.
Enfin, on notera que `BETWEEN` n'appartient pas aux opérateurs listés par le programme officiel (qui
donne $+$, $-$, $\ast$, $/$, $=$, `<>`, `<`, `<=`, `>`, `>=`, `AND`, `OR`, `NOT`) : la double inégalité écrite ci-dessus reste dans
le périmètre exigible.

## Partie II — Classification de spectres de galaxies
### Q6

**Stratégie.** Question de cours : le programme mentionne l'« algorithme des $k$-moyennes » et son «
lien avec l'apprentissage non supervisé ». On attend la boucle affectation / recalcul, la signification
de $k$, et la mention du critère d'arrêt.

**Rédaction.** L'algorithme des $k$-moyennes est une méthode d'apprentissage non supervisé : les
données ne portent aucune étiquette, et l'algorithme les répartit lui-même en groupes homogènes.
Le paramètre $k$ est le **nombre de groupes que l'on impose à l'algorithme de former** :
c'est une donnée d'entrée, choisie a priori, et non un résultat du calcul.
L'algorithme procède ainsi. On dispose de $p$ données munies d'une distance (ici des spectres, vus
comme des vecteurs de $\mathbb{R}^{N}$).

1. Initialisation : on choisit $k$ points de départ appelés centroïdes, par exemple $k$ données tirées au
hasard.
2. Affectation : chaque donnée est rattachée au centroïde dont elle est la plus proche. On obtient
ainsi une partition des données en $k$ groupes.
3. Recalcul : chaque centroïde est remplacé par le barycentre (la moyenne) des données du groupe
qu'il représente — d'où le nom de « $k$-moyennes ».
4. On répète les étapes 2 et 3 jusqu'à stabilisation, c'est-à-dire jusqu'à ce que la partition ne change
plus d'une itération à la suivante.

$y y$

$x x$

**(a) affectation aux centroïdes (** $\star$**) (b) recalcul : chaque** $\star$ **va au barycentre**

**Figure 2** – Une itération des $k$-moyennes avec $k = 3$ sur douze données du plan. En (a) chaque
donnée est rattachée au centroïde le plus proche; en (b) chaque centroïde est déplacé au barycentre
de son groupe (flèches grises). On recommence tant que la partition change.

**Commentaire du correcteur.** Deux affirmations à ne pas écrire. D'abord, $k$ n'est pas le nombre
d'itérations ni le nombre de voisins considérés : c'est le nombre de groupes, et cette confusion avec le
$k$ des $k$ plus proches voisins de la partie III est l'erreur la plus fréquente sur ce couple de questions.
Ensuite, l'algorithme ne converge pas vers un optimum global : le programme précise que « la
démonstration de la convergence n'est pas au programme » et qu'« on observe des convergences vers
des minima locaux » — le résultat dépend donc de l'initialisation aléatoire, ce qui est exactement
l'inconvénient que la sous-partie II.4 cherchera à contourner. Enfin, l'algorithme termine bel et bien
(la partition appartient à un ensemble fini et l'inertie intra-classe décroît), mais rien n'est demandé
ici : le sujet dit « rappeler en quelques phrases », donc on rappelle et on n'écrit pas une page.
### Q7

$\sqrt{N-1 2 (S - S )}$
**Stratégie.** Traduction littérale de la formule $d(S_{1},S_{2}) = \frac{1}{N} \sum_{i=0} 1_{,i} 2_{,i}$ : un accumula-
teur, un parcours en position (les deux listes doivent être parcourues au même indice), une division

par $N$ et une racine carrée. Comme les fonctions préimplémentées sont proscrites, la racine s'écrit
`** 0.5`, comme le fait l'énoncé lui-même dans `distance2`.

**Rédaction.**

`def distance(S1, S2):`
```
"""S1, S2 : listes de flottants de meme longueur N (deux spectres).
Renvoie la distance quadratique moyenne entre ces deux spectres."""
N = len(S1)
d = 0
for i in range(N): # parcours en position : meme indice
d = d + (S1[i] - S2[i])**2 # somme des carres des ecarts
return (d / N)**0.5 # moyenne, puis racine carree
```
Précondition : `len(S1) == len(S2)` et $N \geq 1$ (sinon la division par $N$ est impossible). La fonction
ne modifie ni `S1` ni `S2`. Son coût est $\Theta(N)$ : une itération par composante, chacune à coût constant.
$\square$

**Commentaire du correcteur.** Trois erreurs guettent. Oublier la division par $N$ : on obtient alors
la norme euclidienne et non la **distance quadratique moyenne**, ce qui change toutes les comparaisons
dès que les spectres n'ont pas la même longueur. Oublier la racine : le sujet définit $d$ avec un
radical, et la partie III comparera ces valeurs entre elles — le classement serait inchangé, mais
la spécification serait violée. Enfin, parcourir « en valeur » ( `for v in S1`) empêche d'accéder à
l'élément correspondant de `S2` : c'est ici l'un des rares cas où le parcours en position est obligatoire.
### Q8

**Stratégie.** On parcourt les indices et on retient ceux où **au moins** l'une des deux listes vaut `None`
— c'est un « ou » inclusif, pas un « ou exclusif ». Le résultat est construit par `append` dans une liste
initialement vide.

**Rédaction.**
```
def positions_a_rejeter(S1, S2):
"""S1, S2 : listes de meme longueur, dont certains elements valent None.
Renvoie la liste croissante des indices i tels que S1[i] ou S2[i]
vaut None."""
rejet = []
for i in range(len(S1)):
if S1[i] is None or S2[i] is None:
rejet.append(i)
return rejet
```
La liste renvoyée est automatiquement triée par ordre croissant, puisque les indices sont examinés
dans l'ordre; elle est sans répétition, puisque chaque indice n'est examiné qu'une fois. Coût : $\Theta(N)$
avec $N =$ `len(S1)`, chaque test étant à coût constant. $\square$

**Commentaire du correcteur.** Le point technique est la comparaison à `None` : on écrit `S1[i] is`
`None` (ou, à défaut, `S1[i] == None`), et surtout pas `if not S1[i]`, qui rejetterait aussi toutes les
intensités nulles — une intensité mesurée à $0,0$ est une mesure valide, pas une donnée manquante.
Deuxième piège : écrire deux boucles successives, l'une sur `S1` et l'autre sur `S2`, produirait des

indices en double et une liste non triée, ce qui casserait la soustraction `N - len(a_rejeter)` faite
par `distance2` et `distance3`. Un seul parcours, un seul `if` à deux conditions.
### Q9

**Stratégie.** L'opérateur `in` sur une liste est justement l'une des fonctions que l'annexe interdit
d'utiliser pour trivialiser la question; on écrit donc explicitement la recherche séquentielle, avec
sortie anticipée dès qu'on trouve l'élément.

**Rédaction.**

`def est_absent(element, L):`
```
"""Renvoie True si element n'apparait pas dans la liste L, False sinon."""
for v in L:
if v == element:
return False # trouve : l'element n'est pas absent
return True # parcours complet sans rencontre : element absent
```
Complexité temporelle dans le pire des cas. Posons $r =$ `len(L)`. Le corps de boucle (une comparaison)
coûte un temps constant. Le pire des cas est celui où la boucle n'est jamais interrompue, c'est-à-dire
lorsque `element` est absent de `L` : les $r$ itérations sont alors toutes effectuées. D'où

$C_{pire}(r) = \Theta(r),$ soit un coût linéaire en $r.$

(Le meilleur cas, $\Theta(1)$, correspond à un élément placé en tête; il n'est pas demandé.) $\square$

**Commentaire du correcteur.** Il faut nommer le pire des cas et non se contenter d'écrire «
$O(r)$ » : la question demande une complexité « dans le pire des cas », donc on dit lequel c'est
(élément absent) et pourquoi la sortie anticipée ne joue pas. Un `return` dans la boucle est ici
parfaitement correct et préférable à un drapeau booléen; en revanche, écrire `if v == element:`
`return False` puis `else: return True` à l'intérieur de la boucle est un contresens classique — la
fonction renverrait `True` dès le premier élément différent, sans examiner les suivants.
### Q10

**Stratégie.** Un invariant de boucle est une propriété portant sur les variables, vraie avant la boucle
et préservée par chaque itération, et dont la valeur au terme du parcours donne le résultat cherché.
Ici la seule variable modifiée dans la boucle est `d` : l'invariant doit donc dire ce que vaut `d` en fonction
du nombre d'indices déjà traités.

**Rédaction.** Notons $A$ l'ensemble des indices contenus dans la liste `a_rejeter`. Propriété invariante
de la boucle `for i in range(N)` de `distance2` :

**Invariant** $\mathcal{I}(i)$**.** Au moment d'entamer l'itération d'indice $i$ (pour $0 \leq i \leq N$, la valeur $i = N$
correspondant à la sortie de boucle), la variable `d` vaut

`d` $= \sum_{0\leq j<i}\bigl($ `S1[j]` $-$ `S2[j]` $\bigr)^{2}.$

$j\in/A$

Cet invariant suffit à établir la correction : $\mathcal{I}(0)$ est vraie car la somme vide vaut $0$, ce qui est bien
la valeur d'initialisation de `d`; et $\mathcal{I}(N)$ donne, en sortie de boucle, `d` $= \sum_{j\in/A}($ `S1[j]` $-$ `S2[j]`$)^{2}$, si

sbeieunlesqupeosliativoanlseucronrseenrvvoéyeése. $($ `d`$/m)^{1/2}$ avec $m = N - \vert A\vert$ est exactement la distance calculée sur le $\square$ s

**Commentaire du correcteur.** L'énoncé précise « on ne demande pas de démonstration » : il faut
donc écrire l'invariant, pas la récurrence — mais un invariant **quantifié**, avec la borne $i$ apparaissant
explicitement dans la somme. Deux insuffisances fréquentes : écrire « `d` contient la somme des carrés
des écarts » sans dire **jusqu'où** on a sommé (la propriété n'est alors ni vérifiable ni utilisable), ou
oublier la restriction $j \in/ A$, qui est pourtant tout l'objet de la fonction. On prendra garde enfin à
préciser à quel moment de l'itération l'invariant est évalué (ici : à l'entrée de l'itération $i$); sans cette
précision, l'énoncé de l'invariant est ambigu d'un cran.
### Q11

**Stratégie.** On compte, pour chaque fonction, le nombre d'opérations élémentaires en distinguant
ce qui est à coût constant de ce qui déclenche un parcours. La différence entre les deux implémentations tient entièrement à l'appel est_absent placé dans la boucle de distance2.

**Rédaction.** Posons $N =$ `len(S1)` et $r =$ `len(a_rejeter)`, avec $0 \leq r \leq N$.

**Fonction** `distance2`**.** La boucle effectue $N$ itérations. Chaque itération appelle `est_absent(i,`
`a_rejeter)`, dont on a vu (Q9) que le coût est $O(r)$ et vaut $\Theta(r)$ lorsque `i` n'appartient pas à
`a_rejeter` — ce qui est le cas pour $N - r$ des $N$ indices. Le reste de l'itération est à coût constant.
Le coût total est donc majoré par $N \cdot O(r)$ et minoré par $(N - r) \cdot \Theta(r)$ :

$C_{2}(N,r) = O(Nr),$ et même $\Theta(Nr)$ dès que $r \leq N/2.$

(La minoration $N - r \geq N/2$ donne en effet $(N - r)r \geq Nr/2$ dans ce régime.) En particulier, si $r$
est proportionnel à $N$ — par exemple $r = N/2$, beaucoup de positions défectueuses — le coût est
**quadratique** : $\Theta(N^{2})$.

**Fonction** `distance3`**.** Les deux copies `S1.copy()` et `S2.copy()` coûtent $\Theta(N)$ chacune. La boucle
```
for i in a_rejeter` effectue $r$ itérations à coût constant, soit $\Theta(r)$. La boucle `for i in range(N)
```
effectue $N$ itérations à coût constant, soit $\Theta(N)$. Au total, puisque $r \leq N$ :

$C_{3}(N,r) = \Theta(N + r) = \Theta(N),$ coût linéaire.

**Conclusion.** `distance3` est asymptotiquement meilleure que `distance2` dès que $r$ n'est pas borné :
le prix payé est deux copies de listes (mémoire $\Theta(N)$ supplémentaire), le gain est un facteur $r$ en
temps. $\square$

**Commentaire du correcteur.** La question dit « estimer les complexités ... en fonction de $N$ et
de $r$ » : une réponse en $O(N^{2})$ pour `distance2`, sans faire apparaître $r$, ne répond pas à la question
posée. Symétriquement, annoncer $O(N)$ pour `distance3` sans mentionner les deux copies, c'est passer
à côté du compromis temps/mémoire que l'énoncé met en scène en écrivant deux versions. Un dernier
point de rigueur : `distance3` n'est correcte que parce que remplacer par $0$ les **deux** composantes
d'une position rejetée annule sa contribution $(0 - 0)^{2}$ à la somme — annuler une seule des deux
listes donnerait un résultat faux. C'est d'ailleurs pour cela que les copies sont indispensables : écrire
directement dans `S1` et `S2` détruirait les données de l'appelant.

### Q12

**Stratégie.** L'énoncé fournit `trouve_centroide_le_plus_proche` : la fonction demandée n'est plus
qu'un parcours en valeur de la liste `spectres` avec accumulation des indices renvoyés. On respecte
l'ordre de `spectres`, puisque le résultat doit être indexé de la même façon.

**Rédaction.**
```
def produit_partition(spectres, centroides):
"""spectres : liste de p spectres ; centroides : liste de k centroides.
Renvoie la liste des p indices j tels que centroides[j] soit le centroide
le plus proche du spectre correspondant."""
partitionnement = []
for S in spectres:
j = trouve_centroide_le_plus_proche(S, centroides)
partitionnement.append(j)
return partitionnement
```
Vérification sur l'exemple de l'énoncé : avec `spectres = [S1, S2, S3, S4, S5]` et `centroides =`
```
[C1, C2, C3]`, les spectres `S1`, `S3`, `S4` ont `C2` — d'indice $1$ — pour plus proche centroïde, `S2` a `C3
```
— d'indice $2$ — et `S5` a `C1` — d'indice $0$. La fonction renvoie donc `[1, 2, 1, 1, 0]`, ce qui est bien
la sortie annoncée. $\square$

Coût : $p$ appels à `trouve_centroide_le_plus_proche`, chacun comparant $k$ centroïdes au moyen
de distances entre vecteurs de taille $N$, soit $\Theta(pk N)$ pour l'ensemble.

**Commentaire du correcteur.** L'énoncé impose « il faut utiliser au moins une des fonctions
introduites précédemment » : réécrire à la main la recherche du centroïde le plus proche est donc
hors consigne, même si le code obtenu est juste. Le piège de numérotation est le décalage $0$/ $1$ : les
indices renvoyés sont ceux de la liste `centroides`, donc commencent à $0$ — l'exemple de l'énoncé, où
`C2` donne $1$, est là pour lever l'ambiguïté et il faut prendre le temps de vérifier son code dessus. Enfin,
la liste renvoyée doit avoir exactement $p$ éléments, dans l'ordre de `spectres` : c'est cet alignement
d'indices qui donne un sens à `partitionnement[i]`.
### Q13

**Stratégie.** On assemble les briques : `initialise` fournit les centroïdes de départ, puis on alterne
`produit_partition` (affectation) et `calcule_centroides` (recalcul). Le critère d'arrêt est fixé par
l'énoncé : deux partitionnements successifs identiques. On compare donc les listes avec `!=`, opérateur
que l'annexe autorise explicitement.

**Rédaction.**

`def k_moyennes(spectres, k):`
```
"""spectres : liste de p spectres ; k : nombre de groupes (1 <= k <= p).
Renvoie (centroides, partitionnement) apres convergence :
- centroides : liste de k spectres moyens ;
- partitionnement : liste de p indices, partitionnement[i] etant l'indice
du centroide le plus proche de spectres[i]."""
centroides = initialise(k, spectres) # k spectres tires au hasard
partitionnement = produit_partition(spectres, centroides)
ancien = [] # partition du tour precedent
```

```
while ancien != partitionnement: # tant que la partition bouge
ancien = partitionnement
centroides = calcule_centroides(ancien, spectres) # barycentres
partitionnement = produit_partition(spectres, centroides)
return centroides, partitionnement
```
Correction du couple renvoyé. À la sortie de la boucle, `partitionnement` a été calculé par
`produit_partition` à partir de la liste `centroides` renvoyée : les deux valeurs de retour sont donc
cohérentes entre elles, comme le demande l'énoncé. L'initialisation `ancien = []` garantit qu'on
entre au moins une fois dans la boucle dès que $p \geq 1$, puisque `partitionnement` a alors $p \geq 1$
éléments. Enfin `produit_partition` construit une liste neuve à chaque appel : l'affectation `ancien`
`= partitionnement` ne crée donc pas d'aliasing gênant — la liste pointée par `ancien` n'est jamais
modifiée ensuite. $\square$

Coût d'une itération : $\Theta(pk N)$ pour l'affectation, $\Theta(pN)$ pour le recalcul des barycentres et $\Theta(p)$
pour la comparaison des partitions, soit $\Theta(pk N)$ par tour de boucle.

**Commentaire du correcteur.** Le point délicat est le critère d'arrêt. Comparer les centroïdes
plutôt que les partitions est une variante fréquente mais elle ne respecte pas l'énoncé (« on considèrera que l'algorithme a convergé quand la liste partitionnement est identique entre deux itérations
successives ») et elle est plus fragile, les centroïdes étant des flottants : deux flottants mathématiquement égaux peuvent différer du dernier bit — c'est précisément la mise en garde du programme
sur les comparaisons de flottants. Deuxième piège : oublier de conserver la partition précédente, ou
l'écraser avant la comparaison. Enfin, une boucle `for` avec un nombre fixé d'itérations ne convient
pas : le nombre de tours n'est pas connu à l'avance, c'est bien une boucle `while`. On peut ajouter
par prudence un plafond d'itérations, mais ce n'est pas demandé.
### Q14

**Stratégie.** L'algorithme de l'énoncé est une boucle qui, à chaque tour, extrait le groupe majoritaire
et le retire du jeu de données. On le transcrit directement, en s'appuyant sur `k_moyennes` (Q13) et
sur `principal_et_reste` fournie par l'énoncé. Le test d'arrêt de l'étape 4 porte sur le nombre de
spectres restants.

**Rédaction.**
```
def groupes_de_spectres(spectres):
"""spectres : liste de spectres a classifier.
Renvoie la liste des groupes trouves (liste de listes de spectres).
Les spectres restants (au plus 100) a l'arret ne sont dans aucun groupe."""
groupes = []
restants = spectres.copy() # on ne modifie pas la liste de l'appelant
while len(restants) > 100: # etape 4 : condition de poursuite
# etapes 1 et 2 : k = 10 points de depart, puis k-moyennes
centroides, partitionnement = k_moyennes(restants, 10)
# etape 3 : extraction du groupe majoritaire
principal, reste = principal_et_reste(partitionnement, restants)
groupes.append(principal) # ce groupe devient un groupe de sortie
restants = reste # et quitte la liste a classifier
return groupes
```
Terminaison. À chaque tour, `principal` est non vide : c'est le groupe d'effectif maximal parmi $10$
groupes qui, ensemble, contiennent les `len(restants)` $> 100$ spectres; il en contient donc au moins

$\lceil$ `len(restants)`$/10\rceil \geq 11$. Par conséquent `len(reste)` $\leq$ `len(restants)` $- 11 <$ `len(restants)` :
la quantité `len(restants)`, entière et positive, décroît strictement à chaque itération. C'est un
variant de boucle, la boucle termine. $\square$

**Remarque.** L'énoncé décrit une boucle « faire ... tant que » (le test de l'étape 4 vient après le
premier passage), alors que le code ci-dessus teste avant. Les deux coïncident dès que la liste initiale
compte plus de $100$ spectres, ce qui est le cas ici (près de trois millions de spectres de galaxies); la
version `while` a l'avantage de ne pas appeler `k_moyennes` avec $k = 10$ sur une liste qui pourrait en
compter moins de $10$.

nombre de
spectres
$p0$

$p1$

$p2$
$p^{3}$ seuil
$100$

tour 1 tour 2 tour 3 arrêt :
groupe 1 groupe 2 groupe 3 reste perdu

**Figure 3** – Principe de la question Q14 : à chaque tour, la barre entière représente les spectres encore
à classifier, la partie sombre le groupe majoritaire extrait par `principal_et_reste`, qui devient un
groupe de sortie et disparaît du jeu de données. La boucle s'arrête dès que la barre passe sous le
seuil de $100$ spectres; ces derniers ne sont affectés à aucun groupe.

**Commentaire du correcteur.** Trois écueils. (i) Écrire `restants = spectres` au lieu de
`spectres.copy()` : la liste de l'appelant serait alors mise de côté et l'aliasing rendrait la fonction
destructive — ce n'est pas correct au sens strict ici, puisqu'on réaffecte `restants` plutôt qu'on
ne le modifie en place, mais la copie coûte peu et rend l'intention explicite. (ii) Empiler le reste
au lieu du groupe principal : la fonction `principal_et_reste` renvoie les deux dans cet ordre, et
l'exemple de l'énoncé ( `[S1, S3, S4], [S2, S5]`) permet de vérifier lequel est lequel. (iii) Oublier
que `k_moyennes` renvoie deux valeurs : il faut les déballer, et c'est bien le partitionnement — non les
centroïdes — que consomme `principal_et_reste`. Le commentaire final de l'énoncé (« les derniers
spectres non classés sont perdus ») confirme qu'on ne cherche pas à récupérer `restants` en fin de
parcours.
## Partie III — Classification de spectres stellaires
### Q15

**Stratégie.** Question de cours, symétrique de la Q6 : le programme cite l'« algorithme des $k$ plus
proches voisins avec distance euclidienne » et son « lien avec l'apprentissage supervisé ». On oppose
donc explicitement les deux $k$.

**Rédaction.** L'algorithme des $k$ plus proches voisins est une méthode d'apprentissage supervisé :
on dispose d'un jeu de données de référence dont la classe est connue (ici $7R$ spectres d'étoiles dont
on connaît le type spectral), et l'on veut attribuer une classe à une donnée nouvelle.
Le principe est le suivant. Pour classer une donnée $S$ :

1. on calcule la distance de $S$ à chacune des données de référence;
2. on retient les $k$ références les plus proches de $S$ — ses « $k$ plus proches voisins »;
3. on attribue à $S$ la classe la plus représentée parmi ces $k$ voisins (vote majoritaire).
Le paramètre $k$ est donc le **nombre de voisins consultés pour le vote**. Il gouverne un
compromis : $k$ trop petit rend la décision sensible au bruit et aux références aberrantes (à la limite
$k = 1$, une seule référence décide); $k$ trop grand fait voter des références lointaines, sans rapport
avec $S$, et lisse abusivement les frontières entre classes.

**nce**
**ista**
**ed**
**-ièm**
**=** $k$
**uil**
**se** $S$ **(à classer)**

$k = 8$ **voisins dans le disque :** $5$ **disques (** $\bullet$**) contre** $3$ **carrés (** $\square$**)**
$\Rightarrow S$ **reçoit la classe «** $\bullet$ **», avec un niveau de confiance** $5/8$**.**

**Figure 4** – Vote des $k$ plus proches voisins ( $k = 8$). Le disque en pointillés est centré sur la donnée
à classer et son rayon est la $k$-ième plus petite distance aux références : il contient exactement les $k$
voisins qui votent. Les références extérieures ne participent pas au vote, quelle que soit leur classe.

**Commentaire du correcteur.** La question dit « expliquer simplement » : le vote majoritaire sur
les $k$ plus proches références, et rien d'autre. Deux confusions à éviter : celle avec les $k$-moyennes de
la partie II (là, $k$ = nombre de groupes; ici, $k$ = nombre de voisins) et l'idée qu'il y aurait une «
phase d'apprentissage » — les $k$ plus proches voisins n'entraînent aucun modèle, tout le travail est
fait au moment de la prédiction, ce qui est précisément ce qui rend la méthode coûteuse quand les
références sont nombreuses. Enfin, il est utile mais non exigé de dire que $k$ impair évite les égalités
dans le cas de deux classes; avec $7$ classes et $k = 8$, comme ici, l'égalité reste possible (voir Q20).
### Q16

**Stratégie.** Le vote des $k$ plus proches voisins compte des effectifs bruts. Un déséquilibre des
effectifs de référence se traduit donc directement par un biais du vote, d'autant plus fort que les
classes sont proches. On l'explique, puis on le montre sur le cas chiffré proposé par l'énoncé — et
l'on remarque que le code fourni suppose de surcroît $R$ constant.

**Rédaction.** Pourquoi un $R$ identique. La décision se prend par comparaison d'effectifs : la classe
retenue est celle qui compte le plus de représentants parmi les $k$ voisins. Or, à distance typique égale,
le nombre de références d'une classe présentes dans le voisinage de $S$ est proportionnel à la densité de
références de cette classe. Une classe sur-représentée occupe donc plus de places dans tout voisinage,
indépendamment de la ressemblance réelle entre $S$ et cette classe. Prendre $R$ identique pour toutes
les classes égalise ces densités et fait que le vote ne mesure plus que la proximité spectrale.

Le cas proposé. Supposons les références de type O trois fois plus nombreuses que celles de type
B, les deux types étant spectralement proches. Soit $S$ le spectre d'une étoile réellement de type B.
Comme O et B sont proches, les références des deux types sont mélangées au voisinage de $S$ ; mais

dans ce mélange il y a environ trois fois plus de O que de B. Parmi les $k = 8$ voisins les plus proches,
on attend donc de l'ordre de $6$ références O pour $2$ références B : le vote majoritaire attribue le type
O à une étoile de type B. Le classificateur devient systématiquement biaisé vers la classe la plus
fournie, et ce biais s'exerce d'abord sur la frontière O/B, c'est-à-dire là où la décision est la plus
délicate.

Conséquence sur le code fourni. Le script suppose en outre que les références sont rangées par blocs
de même taille : la ligne 5 calcule `R = len(references) // len(types_spectraux)` et la ligne
17 retrouve la classe d'une référence par `j = i // R`. Avec des effectifs inégaux, ces deux lignes
attribuent les références aux mauvaises classes : le déséquilibre ne biaise plus seulement le vote, il
rend le programme faux. $\square$

**Commentaire du correcteur.** Il faut aller jusqu'au chiffre : « environ $6$ O pour $2$ B parmi $8$
voisins » est la réponse attendue, « cela favorise O » est une paraphrase de la question. On évitera
d'invoquer une pondération des votes par l'inverse des effectifs ou par $1/d$ : ce sont des variantes
réelles de l'algorithme, mais elles ne figurent pas au programme et l'énoncé ne les propose pas —
la réponse demandée est le diagnostic, pas le remède. En revanche, remarquer que le code lui-même
suppose $R$ constant est un vrai point : c'est la lecture attentive de la ligne 5 qui le donne.
### Q17

**Stratégie.** Le paramètre $k$ de `mystere` est formel; sa valeur effective se lit à l'appel.

**Rédaction.** La fonction `mystere` reçoit $k$ en second argument. Le seul appel du script est fait à
la **ligne 26** :
```
26 type_spectral = mystere(S, 8)
```
d'où
$k = 8,$ valeur lue à la ligne $26.$
$\square$

**Commentaire du correcteur.** La tentation est de désigner la ligne 13 ( `seuil = copie_L[k]`),
où $k$ apparaît, mais cette ligne utilise $k$ sans en fixer la valeur : elle ne répond pas à la question «
quelle valeur ». On notera au passage pourquoi la ligne 13 sélectionne bien $k$ voisins et non $k + 1$ :
`copie_L` est triée par ordre croissant, donc `copie_L[k]` est la $(k + 1)$-ième plus petite distance, et
le test strict `L[i] < seuil` de la ligne 16 retient exactement les $k$ distances qui la précèdent — à
condition que les distances soient deux à deux distinctes, hypothèse discutée en Q20.
### Q18

**Stratégie.** L'énoncé demande une ligne par bloc, « sans paraphraser le code » : on donne donc la
fonction du bloc, pas la traduction de ses instructions.

**Rédaction.**
— **Lignes 1 à 5** — mise en place des données d'apprentissage : chargement des spectres de référence,
définition de la liste ordonnée des sept types spectraux et calcul du nombre $R$ de références par
type.
— **Lignes 8 à 11** — mesure de la ressemblance : construction de la liste $L$ des distances du spectre
$S$ à chacune des références, dans l'ordre des références.

— **Lignes 12 à 18** — sélection du voisinage et dépouillement : détermination du seuil qui isole les
$k$ plus proches références, puis comptage, type par type, du nombre de voisins qui en relèvent.
— **Lignes 19 à 22** — décision : renvoi du type spectral majoritaire dans ce voisinage.
— **Lignes 24 à 27** — exploitation : application de la classification à tous les spectres à traiter et
collecte des types obtenus dans la liste `classification`.
$\square$

**Commentaire du correcteur.** Le piège est explicitement désigné par l'énoncé : écrire « la ligne
9 parcourt `references`, la ligne 10 calcule la distance, la ligne 11 l'ajoute à `L` » est une paraphrase
et ne vaut rien. Le découpage proposé par le sujet n'est d'ailleurs pas arbitraire : il fait apparaître
les quatre temps de l'algorithme — préparation des références, calcul des distances, sélection des $k$
voisins et vote — plus la boucle d'application. Le dire en ces termes, c'est répondre.
### Q19

**Stratégie.** Écrire une signature, c'est donner le nom, le type et le rôle de chaque paramètre, le
type et le sens de la valeur de retour, et les préconditions; on mentionne aussi les variables globales
utilisées, car elles font partie du contrat de la fonction.

**Rédaction.**

`def mystere(S, k):`
```
"""Attribue un type spectral a S par vote des k plus proches voisins.
```
`Entrees :`
```
S : liste de N flottants, spectre a classifier, echantillonne exactement
comme les spectres de la liste globale references ;
k : entier, nombre de voisins consultes, avec 0 <= k < len(references).
```
```
Variables globales utilisees (en lecture seule) :
references : liste des 7*R spectres de reference, par blocs de R
selon l'ordre des types de types_spectraux ;
types_spectraux : liste des 7 chaines "O", "B", "A", "F", "G", "K", "M" ;
R : nombre de references par type spectral.
```
```
Sortie : une chaine de caracteres, element de types_spectraux, le type
spectral majoritaire parmi les k references les plus proches de S.
```
```
Effets de bord : aucun (ni S ni les variables globales ne sont modifies)."""
```
En notation abrégée : `mystere` $:$ `list[float]` $\times$ `int` $-\rightarrow$ `str`. $\square$

**Commentaire du correcteur.** Une signature n'est pas seulement une ligne `def` : l'énoncé précise
« on attend en particulier de spécifier les données attendues en entrée et ce que renvoit la fonction
». Trois éléments sont donc à ne pas oublier — le type des éléments de `S` (des flottants, en nombre
égal à celui des références, faute de quoi `distance` échoue), la contrainte $k <$ `len(references)` sans
laquelle la ligne 13 lève une `IndexError`, et le fait que la fonction dépend de trois variables globales.
Cette dernière dépendance est d'ailleurs un défaut de conception, qu'on pourra réutiliser en Q20.

### Q20

**Stratégie.** L'énoncé demande deux défauts en précisant les lignes. On commence par le seul qui
empêche le script de s'exécuter, puis par celui qui fausse silencieusement le résultat — ce sont les
deux plus graves.

**Rédaction. Défaut 1 — ligne 14 : identifiant erroné, le script ne s'exécute pas.** La ligne
14 écrit
```
14 resultats = [0] * len(type_spectraux)
```
alors que la variable définie à la ligne 3 s'appelle `types_spectraux`, avec un « s » — nom d'ailleurs
correctement employé à la ligne 22. Le nom `type_spectraux` n'existant nulle part, l'exécution de
`mystere` lève une `NameError` : aucun spectre n'est classé. C'est une coquille de l'énoncé, que l'on
signale et que l'on corrige en écrivant `len(types_spectraux)`. Toute la suite de la copie suppose
cette correction faite.

**Défaut 2 — lignes 13 et 16 : les distances égales cassent la sélection des voisins.** La sélection repose sur seuil = copie_L[k] puis sur le test strict L[i] < seuil. Elle ne retient exactement
$k$ voisins que si les distances sont deux à deux distinctes. Si plusieurs références sont à la distance
`seuil` de $S$, elles sont toutes rejetées et le vote se fait sur moins de $k$ voisins. Le cas extrême est
réel : si les $k + 1$ plus proches distances sont égales — deux références identiques, ou un spectre
équidistant de plusieurs classes — alors `seuil` est aussi la plus petite distance, aucune référence ne
satisfait `L[i] < seuil`, la liste `resultats` reste nulle, la ligne 19 donne $M = 0$ et la ligne 22 renvoie
`"O"` — le premier type de la liste — sans qu'aucun voisin n'ait voté.

**Autres défauts, plus véniels.**
— Lignes 19 à 22 — égalité dans le vote non traitée. Avec $k = 8$ voisins et $7$ classes, deux classes
peuvent recueillir $4$ voix chacune. Le code renvoie alors la première classe atteignant le maximum
dans l'ordre de `types_spectraux`, c'est-à-dire le type le plus chaud, sans le signaler à l'utilisateur :
le biais est systématique et invisible.
— Ligne 5 — division entière silencieuse. Si `len(references)` n'est pas un multiple de $7$, $R$ est
arrondi par défaut et la ligne 17 ( `j = i // R`) attribue certaines références au mauvais type,
sans aucune erreur à l'exécution.
— Lignes 9 à 12 — coût. Pour chaque spectre à classer, on recalcule les $7R$ distances (coût $\Theta(7RN)$)
puis on trie intégralement la liste des distances alors que seule la $(k + 1)$-ième valeur est utile;
sur les millions de spectres du SDSS, ce coût est le facteur limitant.
— Portée des variables. `references`, `types_spectraux` et `R` sont des globales lues dans `mystere` :
la fonction n'est ni testable isolément ni réutilisable sur un autre jeu de références.
$\square$

**Commentaire du correcteur.** La consigne générale du sujet demande de signaler ce qui semble
être une erreur d'énoncé et de poursuivre en expliquant les initiatives prises : c'est exactement ce
qu'appelle le défaut 1, et il ne faut ni le passer sous silence ni s'y arrêter. Sur le défaut 2, la rigueur
consiste à exhiber un cas concret — deux spectres de référence identiques suffisent — plutôt qu'à
écrire « il peut y avoir des problèmes d'égalité ». Enfin, on prendra garde à ne pas compter comme
un défaut ce qui n'en est pas : la ligne 13 est correcte sous l'hypothèse de distances distinctes, et
l'usage de `max` à la ligne 19 n'a rien de fautif dans un code fourni par l'énoncé, même si les candidats
n'ont pas le droit de l'employer eux-mêmes.

### Q21

**Stratégie.** Le niveau de confiance naturel dans un vote majoritaire est la proportion de voix
obtenues par la classe gagnante. On compte donc le nombre effectif de votants (qui n'est pas toujours
$k$, cf. Q20) et l'on renvoie le couple (type, fraction). On en profite pour remplacer `max`, interdit aux
candidats, par une recherche explicite du maximum, et pour protéger la division.

**Rédaction.**

`def mystere(S, k):`
```
"""Comme precedemment, mais renvoie un couple (type_spectral, confiance) ou
confiance est la proportion des voisins effectivement pris en compte qui
relevent du type renvoye ; confiance vaut 1.0 en cas d'unanimite et se
rapproche de 1/7 quand le voisinage est indecis.
Renvoie (None, 0.0) si aucun voisin n'a pu etre selectionne."""
L = []
for Sref in references:
d = distance(S, Sref)
L.append(d)
copie_L = copie_ordonnee(L)
seuil = copie_L[k]
resultats = [0] * len(types_spectraux) # ligne 14 corrigee, cf. Q20
total = 0 # nombre de voisins ayant vraiment vote
for i in range(len(references)):
if L[i] < seuil:
j = i // R
resultats[j] = resultats[j] + 1
total = total + 1
if total == 0: # aucun voisin : on ne decide pas
return None, 0.0
imax = 0 # maximum cherche sans utiliser max()
for i in range(len(resultats)):
if resultats[i] > resultats[imax]:
imax = i
return types_spectraux[imax], resultats[imax] / total
```
Lecture du résultat. Avec $k = 8$ : un retour `("F", 1.0)` signifie que les huit voisins sont de type F —
classification sûre; un retour `("O", 0.5)` signifie que quatre voisins seulement sur huit sont de type
O, les autres se répartissant ailleurs — la frontière de classe est douteuse et l'astronome sait qu'il
doit vérifier ce spectre à la main. L'appel de la ligne 26 s'adapte en `type_spectral, confiance =`
`mystere(S, 8)`. $\square$

**Remarque.** En cas d'égalité entre deux classes, cette version renvoie encore la première dans l'ordre
de `types_spectraux`, mais la confiance affichée ( $4/8 = 0,5$) rend l'ambiguïté visible : c'est précisément l'intérêt de la modification demandée.

**Commentaire du correcteur.** Le choix du dénominateur est le point à justifier : diviser par $k$
paraît naturel, mais `total` peut être inférieur à $k$ (défaut 2 de la Q20); diviser par `total` donne
alors la vraie proportion des voix exprimées. Une autre mesure de confiance est recevable — l'écart
entre la classe gagnante et la deuxième, ou la distance moyenne aux voisins retenus — à condition
d'expliquer ce qu'elle mesure et de la normaliser. Ce qui ne l'est pas : renvoyer une « confiance »
sans dire entre quelles bornes elle varie, ou renvoyer la distance brute au plus proche voisin, qui
dépend de l'unité choisie pour les intensités et n'est donc pas comparable d'un spectre à l'autre.

### Q22

**Stratégie.** La matrice de confusion figure explicitement au programme, en regard des $k$ plus
proches voisins. On en donne la définition générale, puis l'algorithme d'évaluation sur les références
— en signalant que classer une référence en la laissant dans le jeu de références la place à distance
nulle d'elle-même et fausse l'évaluation.

**Rédaction.** Définition. Soit un classificateur devant répartir des données entre $c$ classes numérotées
$0,...,c - 1$, et un jeu de données dont la classe réelle est connue. La **matrice de confusion** est la
matrice carrée $M$ de taille $c \times c$ dont le coefficient $M_{a,b}$ est le nombre de données de classe réelle $a$
que le classificateur a rangées dans la classe $b$.
Ses termes diagonaux $M_{a,a}$ comptent les classifications correctes; les termes hors diagonale localisent les erreurs, et disent lesquelles : un coefficient $M_{B,O}$ élevé signifie que les étoiles B sont prises
pour des O. La somme de la ligne $a$ est l'effectif réel de la classe $a$, la somme de la colonne $b$ l'effectif
prédit; la somme de la diagonale divisée par la somme totale est le taux de bonne classification.

Algorithme, en langage naturel.
1. Créer une table $M$ de $7$ lignes et $7$ colonnes, initialisée à zéro, les lignes et les colonnes étant
indexées dans l'ordre de `types_spectraux`.
2. Pour chaque référence, repérée par son indice $i$ dans la liste `references` :
(a) son type réel est connu par construction de la liste : c'est le type d'indice $a = i$`//` $R$;
(b) construire un jeu de références privé de cette référence ;
(c) classer le spectre `references[i]` par l'algorithme des $k$ plus proches voisins appliqué à ce
jeu réduit; soit $b$ l'indice du type obtenu;
(d) ajouter $1$ à la case $M[a][b]$.
3. Renvoyer $M$.

Pourquoi retirer la référence testée (étape 2b). Si on la laisse dans le jeu, elle est à distance $0$ d'ellemême, donc toujours son propre plus proche voisin : elle vote pour sa vraie classe et la matrice
obtenue est optimiste. Ce retrait — l'évaluation « un contre tous les autres » — est indispensable
pour que la matrice mesure le pouvoir de généralisation du classificateur et non sa capacité à recopier
ses propres données. Corollairement, l'indexation par $i$`//` $R$ doit être recalculée sur le jeu réduit,
puisque le retrait d'un élément décale les indices suivants. $\square$

**type prédit** $b$
O B A F G K M
O
B
$a$ **l** A **case grisée** : diagonale $Ma,a$,
**eé** les classifications correctes
**r** F
**ep case blanche** : confusion $Ma,b$
**yt** G avec $a /= b$; on les attend surtout
K près de la diagonale (O/B, B/A, ...),
les types adjacents étant proches
M

**Figure 5** – Structure d'une matrice de confusion à $7$ classes. Chaque ligne correspond à un type
spectral réel, chaque colonne au type prédit; le coefficient $M_{a,b}$ compte les spectres de type $a$ classés
en $b$. Une classification parfaite est une matrice diagonale.

**Commentaire du correcteur.** Deux exigences distinctes dans l'énoncé : définir et proposer un
algorithme. La définition doit fixer la convention (lignes = classes réelles, colonnes = classes prédites,
ou l'inverse) : les deux conventions existent, ce qui compte est de dire laquelle on adopte et de s'y
tenir. L'algorithme, lui, est demandé « en langage naturel » : on n'écrit donc pas de code Python,
mais on reste assez précis pour qu'il soit exécutable — notamment sur le point qui fait la valeur
de la réponse, le retrait de la référence testée. Une matrice de confusion établie sans ce retrait sera
diagonale et ne mesurera rien : c'est l'erreur de méthode la plus lourde de conséquences ici.
## Partie IV — Reconnaissance des filaments galactiques

**B B**
**4**
**C 6 4 C**
**2 2**
**1 1**
**7 6 A A**

**5 3 5 3**
**D 6 D**
**E E**

**(a) graphe** $\mathcal{G}$ **complet,** $N = 5$ **(b) arbre couvrant minimal, poids** $11$

**Figure 6** – Le graphe-jouet de la figure 2 de l'énoncé, redessiné avec toutes ses pondérations (a),
et l'arbre couvrant de poids minimal obtenu en démarrant de E (b). L'ordre de remplissage est
E-B-A-C-D et la somme des pondérations vaut $2 + 3 + 1 + 5 = 11$.
### Q23

**Signalement.** Le graphe-jouet à $7$ sommets de cette question figure sur le Document Réponse, qui
n'est pas joint à l'énoncé dont nous disposons; ses pondérations nous sont donc inconnues. Conformément à la consigne du sujet, nous le signalons et nous poursuivons en explicitant intégralement la
procédure — sous la forme d'un tableau de suivi directement transposable au graphe du DR — puis
en la déroulant sur un graphe à $7$ sommets construit ici pour l'exemple. Aucune valeur numérique
attribuée au graphe du DR ne serait autre chose qu'une invention; le tableau ci-dessous, lui, est la
réponse.

**Stratégie.** L'algorithme glouton de l'énoncé se conduit à la main par un tableau à une ligne par
étape : on y tient à jour, pour chaque sommet hors de l'arbre, la plus petite pondération le reliant à
un sommet déjà inclus, et l'on ajoute à chaque étape le minimum de cette ligne. C'est exactement
ce que fera plus loin l'algorithme de Prim avec le dictionnaire **dist**.

**Rédaction.** Procédure à appliquer au graphe du DR, en partant de D.
1. Placer D dans l'arbre. Écrire, pour chacun des $6$ autres sommets, la pondération de l'arête qui
le relie à D ( $+\infty$ s'il n'y en a pas).
2. Choisir le sommet dont la valeur inscrite est la plus petite : c'est le sommet ajouté, et l'arête
correspondante est retenue.
3. Mettre à jour la ligne : pour chaque sommet encore hors de l'arbre, remplacer sa valeur par la
pondération de l'arête le reliant au sommet qu'on vient d'ajouter, si celle-ci est plus petite.
4. Reprendre en 2 tant qu'il reste des sommets hors de l'arbre. Après $6$ ajouts, l'arbre compte $7$
sommets et $6$ arêtes.

La réponse attendue est alors : l'ordre d'ajout des sept sommets (D en tête), le dessin des six arêtes
retenues, et la somme de leurs pondérations.

Déroulement complet sur un graphe à $7$ sommets d'illustration. Prenons le graphe $\mathcal{H}$ de la figure
ci-dessous, à $7$ sommets et $12$ arêtes de poids deux à deux distincts. Le tableau de suivi, en partant
de D, s'écrit ( $\infty$ pour « pas encore d'arête connue », en gras le minimum choisi, « — » pour un
sommet déjà dans l'arbre) :

étape A B C D E F G

init. (D) $\infty 7 5$ — $3 8 \infty$
+ E ( $DE = 3$) $\infty 7 5$ — — $6 11$
+ C ( $DC = 5$) $9 2$ — — — $6 11$
+ B ( $CB = 2$) $4$ — — — — $6 11$
+ A ( $BA = 4$) — — — — — $6 11$
+ F ( $EF = 6$) — — — — — — $1$
+ G ( $FG = 1$) — — — — — — —

D'où, pour ce graphe d'illustration :

ordre d'ajout : D–E–C–B–A–F–G

arêtes retenues : $DE = 3, DC = 5, CB = 2, BA = 4, EF = 6, FG = 1;$ somme $= 21.$

On vérifie le décompte : $6 = 7 - 1$ arêtes, comme l'exige la caractérisation 2 des arbres rappelée par
l'énoncé, et $3 + 5 + 2 + 4 + 6 + 1 = 21$. $\square$

**B B**
**4 4**
**A F A F**
**9 2 10 2**

**C 6 1 C 6 1**
**7 8**
**5 12 E 5 E**
**3 11 G 3 G**

**D D**

**(a) graphe d'illustration** $\mathcal{H}$ **(b) arbre couvrant minimal, poids** $21$

**Figure 7** – Graphe d'illustration à $7$ sommets construit pour cette copie (le graphe du Document
Réponse n'est pas reproduit dans l'énoncé) et son arbre couvrant de poids minimal. Cet arbre est le
même quel que soit le sommet de départ, les $12$ poids étant deux à deux distincts.

**Commentaire du correcteur.** La question évalue trois choses distinctes : l'ordre d'ajout (qui
dépend du sommet de départ), le dessin de l'arbre (qui n'en dépend pas ici), et la somme (qui n'en
dépend pas non plus). Le mécanisme d'erreur le plus courant est de choisir, à chaque étape, l'arête la
plus légère du graphe entier — ce qui est l'algorithme de Kruskal, pas celui de l'énoncé — ou l'arête
la plus légère issue du dernier sommet ajouté seulement, alors que la sélection porte sur toutes les
arêtes reliant l'arbre à l'extérieur. La discipline du tableau de suivi évite les deux : à l'étape « + C
», par exemple, on choisit $CB = 2$ et non l'arête sortant de C la plus légère, mais bien le minimum
de toute la ligne. On prendra garde enfin à ne jamais ajouter une arête entre deux sommets déjà
dans l'arbre : elle créerait un cycle et l'objet obtenu ne serait plus un arbre.

### Q24

**Stratégie.** On refait tourner la procédure depuis un autre sommet et l'on compare non pas les
ordres d'ajout — qui diffèrent nécessairement, puisque le premier sommet change — mais les ensembles d'arêtes retenues et les sommes obtenues. Le commentaire attendu est la conséquence de
l'unicité annoncée juste après par l'énoncé.

**Rédaction.** Déroulement au départ de F sur le graphe d'illustration $\mathcal{H}$.

étape A B C D E F G

init. (F) $\infty \infty \infty 8 6$ — $1$
+ G ( $FG = 1$) $\infty \infty \infty 8 6$ — —
+ E ( $FE = 6$) $\infty 10 12 3$ — — —
+ D ( $ED = 3$) $\infty 7 5$ — — — —
+ C ( $DC = 5$) $9 2$ — — — — —
+ B ( $CB = 2$) $4$ — — — — — —
+ A ( $BA = 4$) — — — — — — —

D'où
ordre d'ajout : F–G–E–D–C–B–A

arêtes retenues : $FG = 1, FE = 6, ED = 3, DC = 5, CB = 2, BA = 4;$ somme $= 21.$

**Commentaire.** L'ordre d'ajout des sommets est différent : il commence par F et non par D, et
les sept sommets sont parcourus dans un ordre entièrement distinct. En revanche l'ensemble des
six arêtes retenues est le même : $\{FG,EF,DE,CD,BC,AB\}$, et la somme des pondérations est
identique, égale à $21$.
Ce n'est pas un hasard : l'énoncé énonce juste après que « pour garantir l'unicité, il suffit que
toutes les arêtes soient de poids différents ». Les poids du graphe $\mathcal{H}$ étant deux à deux distincts,
l'arbre couvrant de poids minimal est unique; or la procédure gloutonne produit, quel que soit le
sommet de départ, un arbre couvrant de poids minimal. Elle produit donc toujours celui-là. Le
sommet de départ n'influe que sur l'ordre de construction, jamais sur le résultat.
C'est ce qui rend la méthode utilisable sur les galaxies : les poids y sont des carrés de distances
entre points tirés dans l'espace, donc distincts en pratique, et l'astronome peut lancer l'algorithme
depuis n'importe quelle galaxie sans que le filament détecté en dépende. $\square$

**Commentaire du correcteur.** Le mot « commenter » appelle la conclusion structurelle, pas
le simple constat « on retrouve le même arbre ». Il faut donc relier explicitement l'observation à
l'hypothèse de poids distincts, et distinguer les trois objets : l'ordre d'ajout (dépend du départ),
l'ensemble d'arêtes (n'en dépend pas si les poids sont distincts), la somme des poids (n'en dépend
jamais, puisque c'est le minimum d'une fonction sur l'ensemble des arbres couvrants). Attention à
la réciproque, souvent écrite à tort : des poids distincts suffisent à l'unicité, mais ne lui sont pas
nécessaires — un graphe peut avoir des poids répétés et un unique arbre couvrant minimal.
### Q25

**Stratégie.** Traduction directe de $p_{ij} = (x_{i} - x_{j})^{2} + (y_{i} - y_{j})^{2} + (z_{i} - z_{j})^{2}$. Les coordonnées sont
des triplets : on peut les indexer, ce qui permet d'écrire la somme comme une boucle sur les trois
composantes plutôt que par trois termes recopiés.

**Rédaction.**

`def poids(coords, i, j):`
```
"""coords : liste de triplets (x, y, z) ; i, j : indices de deux galaxies.
Renvoie le poids de l'arete ij, c'est-a-dire le CARRE de la distance
euclidienne entre les galaxies i et j."""
p = 0
for c in range(3): # c = 0, 1, 2 pour x, y et z
p = p + (coords[i][c] - coords[j][c])**2
return p
```
Vérification sur l'exemple de l'énoncé. Avec `gal0 = (0, 1, 5)` et `gal2 = (3, 2, 5)`, la fonction
calcule
$(0 - 3)^{2} + (1 - 2)^{2} + (5 - 5)^{2} = 9 + 1 + 0 = 10,$
qui est bien la valeur annoncée. Coût : $\Theta(1)$ — trois soustractions, trois carrés, deux additions. $\square$

**Commentaire du correcteur.** Le piège est dans le mot « poids » : l'énoncé $\surd$ nit $p_{ij}$ comme le
$\frac{défi}{10\surd}$
carré de la distance euclidienne, sans racine, et l'exemple numérique ( $10$ et non ) est là pour lever
tout doute. Prendre la racine ne changerait pas l'arbre obtenu — la fonction $t \mapsto t$ est strictement
croissante sur $\mathbb{R}^{+}$, donc elle préserve l'ordre des poids et donc les choix de l'algorithme glouton —
mais changerait toutes les sommes de pondérations et fausserait la longueur moyenne $\ell_{m}$ de la Q33.
Second point : la fonction reçoit `coords` et deux indices, pas deux triplets; se tromper sur ce contrat
casse tous les appels de la Q26.
### Q26

**Stratégie.** La matrice d'adjacence d'un graphe pondéré à $N$ sommets est le tableau $N \times N$ des
poids. On la construit ligne par ligne, chaque ligne étant une liste construite par `append`, puis ajoutée
à la liste des lignes.

**Rédaction.**

`def matrice_adjacence(coords):`
```
"""coords : liste des N triplets de coordonnees des galaxies.
Renvoie la matrice d'adjacence M du graphe pondere complet associe,
liste de N listes de N flottants : M[i][j] est le poids de l'arete ij."""
N = len(coords)
M = []
for i in range(N):
ligne = []
for j in range(N):
ligne.append(poids(coords, i, j))
M.append(ligne)
return M
```
Ptaruraoxdpubriiotéutléceslefasdietabqlsaueenmtleeastgrdircauepghorebatepeshnteuneso.inmEpolllreeie.enCsttéoû;stysamendétiatreigqmounpeasl(e: $M$ e $\Theta$ s $[$ t $i(]N[$ n $ju_{2}])$ ll $=$ eap( $MM$ pe $\left[$ l $j$ s $i\right]\left[$ à $ii\right]$, `p` $=$ `o` c `i` a $0$ `d` r) `s`, $p$, $c^{i}e^{j}$ chq $=$ auciu $p$ c $n^{j}o^{i}$)re,rnecs $\Theta$ epo $($ q $1$ nu$)$ di,

soit $\Theta(N^{2})$; coût en mémoire : $\Theta(N^{2})$ flottants. $\square$

**Remarque.** On peut économiser la moitié des appels en exploitant la symétrie (calculer $M[i][j]$ pour
$j < i$ et recopier), mais le coût asymptotique reste $\Theta(N^{2})$ et le gain ne justifie pas la complication.
C'est en revanche la représentation matricielle elle-même qui est coûteuse : pour $N = 10^{5}$ galaxies,
elle demanderait $10^{10}$ flottants. C'est la limite pratique de toute la partie IV, à garder en tête.

**Commentaire du correcteur.** Deux erreurs de construction sont fréquentes. La première est
d'écrire `M = [[0]*N]*N` : les $N$ lignes sont alors le même objet liste, et modifier `M[0][0]` modifie
toute la colonne — c'est un piège classique de Python, et la construction par `append` ci-dessus l'évite
naturellement. La seconde est de sortir `ligne = []` de la boucle sur `i` : on empilerait alors $N$ fois la
même ligne d'une longueur $N^{2}$. Enfin, la diagonale nulle mérite une phrase : c'est elle qui garantit,
en Q28-Q30, qu'un sommet déjà traité n'est jamais réintroduit à distance $0$ dans `dist` — il en a été
retiré.
### Q27

**Stratégie.** Le dictionnaire `dist` doit contenir tous les sommets au départ, avec la valeur $+\infty$, sauf
le sommet de départ qui est à distance nulle de l'arbre (réduit à lui-même). La taille du graphe se
lit sur `len(G)`, nombre de lignes de la matrice d'adjacence.

**Rédaction.**
```
def initialisation_distance(G, depart):
"""G : matrice d'adjacence (liste de N listes) ; depart : numero de
la galaxie de depart, entre 0 et N-1.
Renvoie le dictionnaire dist dont les clefs sont les N galaxies, de valeur
float('inf') sauf depart, de valeur 0."""
dist = {}
for i in range(len(G)):
dist[i] = float('inf')
dist[depart] = 0
return dist
```
Coût : $\Theta(N)$ — une insertion à coût constant par sommet, l'énoncé précisant en annexe que l'accès
à un dictionnaire est de complexité constante dans le pire des cas. $\square$

**Commentaire du correcteur.** La subtilité est que `depart` figure dans `dist` au départ, avec la
valeur $0$ : c'est ce qui garantit qu'il sera le premier extrait par `recherche_distance_minimale` — sa
distance étant strictement inférieure à $+\infty$ d'après la note 3 de l'énoncé — et donc le premier sommet
placé dans l'arbre. L'exclure de `dist` donnerait un arbre à $N - 1$ sommets seulement. Autre point :
l'écriture `dist[depart] = 0` vient après la boucle, sans quoi elle serait écrasée. Enfin, `len(G)` et
non `len(G[0])` : les deux valent $N$ ici puisque la matrice est carrée, mais c'est le nombre de sommets
que l'on veut nommer.
### Q28

**Stratégie.** On cherche le minimum d'un dictionnaire sans utiliser `min`, proscrit par l'annexe :
parcours des couples clef-valeur avec mémorisation du meilleur candidat. L'énoncé précise que la
fonction modifie `dist` : elle doit en retirer le sommet choisi, faute de quoi la boucle `while len(dist)`
`!= 0` de `arbre_couvrant_minimal` ne terminerait jamais.

**Rédaction.**
```
def recherche_distance_minimale(dist):
"""dist : dictionnaire non vide {galaxie : distance a l'arbre}.
Renvoie la galaxie de distance minimale ET la retire du dictionnaire dist
(modification en place, visible depuis l'appelant)."""
```

`xmin = None`
`dmin = float('inf')`
`for x, d in dist.items():`
```
if xmin is None or d < dmin: # premier candidat, ou meilleur
xmin = x
dmin = d
del dist[xmin] # le sommet choisi entre dans l'arbre
return xmin
```
Deux points de rigueur. (i) L'initialisation par `xmin = None` et le test `xmin is None or d < dmin`
sont indispensables : si toutes les valeurs de `dist` valent $+\infty$ — ce qui arrive dès qu'un sommet
n'est relié à l'arbre par aucune arête, donc sur un graphe non connexe — le test `d < dmin` seul ne
serait jamais vrai (l'énoncé rappelle en note 3 que $+\infty$ n'est pas strictement inférieur à lui-même) et
`xmin` resterait indéfini. Avec cette écriture, la fonction renvoie alors le premier sommet rencontré, ce
qui reste cohérent. (ii) La suppression `del dist[xmin]` est la modification annoncée par l'énoncé;
`dist.pop(xmin)` ferait la même chose.

Coût : $\Theta(\vert$ `dist` $\vert)$ pour le parcours, plus $\Theta(1)$ pour la suppression, soit $O(N)$. $\square$

**Commentaire du correcteur.** Le point qui décide de la correction du programme entier est le
retrait de la clef : sans lui, `len(dist)` ne décroît pas, la boucle principale tourne indéfiniment et
l'algorithme n'a plus de variant (cf. Q29). L'énoncé insiste d'ailleurs lourdement — « la fonction
modifie le dictionnaire `dist` sans pour autant le renvoyer, mais ... la modification sera visible depuis
la fonction principale » — c'est une indication, pas une remarque de style. Second piège : itérer sur
`dist.items()` tout en supprimant une clef pendant le parcours provoquerait une erreur d'exécution
en Python; ici la suppression a bien lieu après la boucle.
### Q29

**Stratégie.** Un variant de boucle est une quantité entière positive qui décroît strictement à chaque
itération : son existence force la terminaison, une suite d'entiers positifs strictement décroissante
étant finie. On l'exhibe sur la boucle `while` de `arbre_couvrant_minimal`, dont la condition est
`len(dist) != 0`.

**Rédaction. Variant proposé :** $V =$ `len(dist)`, le nombre de clefs du dictionnaire `dist`.

$V$ est bien un variant.
— $V$ est un entier naturel : c'est le cardinal d'un ensemble fini de clefs, donc $V \geq 0$ à tout instant.
— $V$ décroît strictement à chaque itération. Le corps de boucle effectue deux actions. L'appel
```
recherche_distance_minimale(dist)` retire exactement une clef de `dist` (instruction `del
```
`dist[xmin]`, Q28) : $V$ diminue de $1$. L'appel `mise_a_jour(dist, pred, x, G)` ne fait, lui, que
modifier des valeurs de clefs déjà présentes — son seul accès à `dist` est `dist[y] = G[x][y]`
placé dans une branche `if y in dist` — et n'y ajoute donc aucune clef; les insertions qu'elle
réalise portent sur `pred`, qui est un autre dictionnaire. Au total, chaque itération fait passer $V$
de $v$ à $v - 1$.
— Conclusion. La suite des valeurs prises par $V$ au début des itérations successives est une suite
d'entiers naturels strictement décroissante; elle est donc finie. La boucle s'arrête, et comme $V$
vaut $N$ avant la boucle (initialisation de la Q27) et décroît de $1$ par tour, elle effectue exactement
$N$ itérations avant que la condition `len(dist) != 0` ne devienne fausse.
La fonction `arbre_couvrant_minimal` termine, après exactement $N$ itérations.
$\square$

**Commentaire du correcteur.** La question demande « en exhibant un variant adéquat et en
justifiant rapidement que ce soit un variant » : les deux propriétés — entier positif, décroissance
stricte — doivent être écrites, et la décroissance stricte doit être prouvée en examinant tout le corps
de boucle, y compris `mise_a_jour`. C'est le seul point réellement démonstratif : il faut lire le code
de `mise_a_jour` fourni par l'énoncé et constater que `dist[y] = G[x][y]` est protégé par `if y in`
`dist`, donc n'ajoute jamais de clef. Un candidat qui écrit « le nombre de sommets restants diminue »
sans cette vérification n'a pas prouvé la terminaison : c'est précisément l'endroit où un `if` manquant
la ferait échouer. On n'oubliera pas non plus que la terminaison n'est pas la correction : rien ici ne
démontre que l'arbre obtenu est de poids minimal, et ce n'est pas demandé.
### Q30

**Stratégie.** On établit d'abord le coût de chacune des trois fonctions annexes, puis on multiplie par
le nombre d'itérations, connu exactement grâce à la Q29. L'annexe autorise à compter l'appartenance
d'une clef à un dictionnaire pour $\Theta(1)$ dans le pire des cas, ce qui est essentiel ici.

**Rédaction.** Notons $N$ le nombre de galaxies, c'est-à-dire `len(G)`.

**1.** `initialisation_distance(G, depart)` — une boucle de $N$ itérations, chacune effectuant une
insertion dans un dictionnaire, à coût constant, plus une affectation finale :

$C_{init}(N) = \Theta(N).$

**2.** `recherche_distance_minimale(dist)` — un parcours des couples clef-valeur de `dist`, à coût
constant par couple, puis une suppression en $\Theta(1)$. Comme `dist` contient au plus $N$ clefs :

$C_{rech}(N) = O(N).$

Plus précisément, à l'itération numéro $t$ (avec $t = 0,...,N - 1$), `dist` contient $N - t$ clefs et le coût
est $\Theta(N - t)$.

**3.** `mise_a_jour(dist, pred, x, G)` — une boucle `for y in range(len(G))` de $N$ itérations;
chaque itération teste `y in dist` ( $\Theta(1)$ d'après l'annexe), lit `G[x][y]` ( $\Theta(1)$, accès dans une liste de
listes) et effectue au plus deux affectations ( $\Theta(1)$) :

$C_{maj}(N) = \Theta(N).$

**4. Assemblage.** D'après la Q29, la boucle `while` effectue exactement $N$ itérations, chacune composée d'un appel à recherche_distance_minimale et d'un appel à mise_a_jour. Le coût total est
donc

$C(N) = C_{init}(N) + \sum_{t=0}^{N-1}\bigl(\Theta(N - t) + \Theta(N)\bigr) = \Theta(N) + \Theta\bigl(\frac{N(N + 1)}{2}\bigr) + \Theta(N^{2}),$

d'où
$C(N) = \Theta(N^{2})$ dans le pire des cas.

Remarque de contexte. Ce coût quadratique est optimal pour cette représentation : la matrice d'adjacence compte déjà $N^{2}$ coefficients, que la seule construction (Q26) impose de parcourir. Sur les
$10^{5}$ à $10^{6}$ galaxies d'un relevé réel, $N^{2}$ atteint $10^{10}$ à $10^{12}$ opérations : c'est la raison pour laquelle
les astronomes travaillent sur des sous-échantillons ou sur des graphes creux, où l'on ne relie que les
galaxies déjà voisines. $\square$

**Commentaire du correcteur.** L'énoncé demande de « détailler brièvement chaque point du
raisonnement, notamment les complexités pour chacune des fonctions » : annoncer $O(N^{2})$ sans les
trois coûts intermédiaires ne répond pas. Deux justifications sont attendues nommément. D'une part,
le nombre d'itérations de la boucle `while` vaut exactement $N$ — c'est le variant de la Q29 qui le
donne, et c'est la seule question de la partie qui réutilise une question antérieure. D'autre part, le test
`y in dist` coûte $\Theta(1)$ parce que **dist** est un dictionnaire et que l'annexe le stipule; le même test
sur une liste coûterait $\Theta(N)$ et le total passerait à $\Theta(N^{3})$. C'est tout l'intérêt du choix de structure
fait par l'énoncé, et le dire vaut mieux que de le supposer.
### Q31

**Stratégie.** Compter, pour chaque galaxie, le nombre de fois où elle apparaît comme valeur du
dictionnaire `arbre`. Un unique parcours des couples clef-valeur suffit, en incrémentant un compteur
stocké dans un dictionnaire : c'est le procédé qui donne le $O(n)$ demandé, là où une double boucle
donnerait $O(n^{2})$.

**Rédaction.**
```
def dico_galaxies_avec_successeurs(arbre):
"""arbre : dictionnaire {galaxie : sa predecesseure dans l'arbre}.
Renvoie {galaxie x : nombre de galaxies y telles que arbre[y] == x},
restreint aux galaxies ayant au moins un successeur."""
nb_succ = {}
for y in arbre: # parcours des clefs : n iterations
x = arbre[y] # x predecesseure de y : y successeur de x
if x in nb_succ: # appartenance a un dictionnaire : O(1)
nb_succ[x] = nb_succ[x] + 1
else:
nb_succ[x] = 1 # premier successeur recense pour x
return nb_succ
```
Complexité. La boucle effectue $n =$ `len(arbre)` itérations; chacune comporte un accès en lecture,
un test d'appartenance et une écriture dans un dictionnaire, tous en $\Theta(1)$ dans le pire des cas d'après
l'annexe. D'où un coût
$\Theta(n),$ conforme au $O(n)$ demandé.

Deux propriétés que la fonction respecte, conformément à l'énoncé. Une galaxie sans successeur n'est
jamais écrite comme clef, puisqu'une clef n'est créée qu'au moment où l'on rencontre un successeur.
Et une galaxie qui est prédécesseure sans être clef de `arbre` — c'est le cas de la racine `depart`, qui
n'a pas de prédécesseur et n'apparaît donc jamais en clef — figure bien dans le résultat : elle est vue
comme valeur `x = arbre[y]`, ce qui suffit à l'insérer dans `nb_succ`. $\square$

**Commentaire du correcteur.** La solution naïve — pour chaque galaxie $x$, parcourir tout l'arbre
pour compter les $y$ tels que `arbre[y] == x` — est correcte mais en $O(n^{2})$, et l'énoncé demande
explicitement de faire mieux. Le passage de $n^{2}$ à $n$ tient entièrement au renversement du point de
vue : au lieu d'interroger chaque prédécesseur potentiel, on laisse chaque arête déclarer son extrémité.
C'est le même mouvement que le comptage par dictionnaire (ou par « table de hachage ») que le
programme place au chapitre des dictionnaires. Piège de rédaction : ne pas confondre les deux sens
de l'arête. Dans `arbre`, la clef est le successeur et la valeur le prédécesseur ; c'est donc bien la valeur,
non la clef, qu'on utilise comme clef du dictionnaire construit.

### Q32

**Stratégie.** On lit la fonction ligne à ligne pour identifier ce qui est conservé — les galaxies présentes
dans `nb_succ`, c'est-à-dire celles qui ont au moins un successeur — puis on interprète l'opération en
termes de graphe et on itère mentalement.

**Rédaction.** Ce que fait la fonction. À chaque tour de la boucle `for i in range(nb_etapes)`, la
fonction recense d'abord, par la Q31, les galaxies ayant au moins un successeur, puis reconstruit
un dictionnaire `arbre_elague` en ne conservant que les clefs `gal` figurant dans ce recensement.
Autrement dit :

Un tour de boucle **supprime de l'arbre toutes les galaxies qui n'ont aucun successeur**,
c'est-à-dire toutes les feuilles du graphe orienté (les extrémités des branches), en même temps
que l'arête qui les rattache à leur prédécesseure.

La fonction répète cette opération `nb_etapes` fois. Comme la suppression d'une feuille peut priver
sa prédécesseure de son dernier successeur, celle-ci devient feuille à son tour et disparaît au tour
suivant : `elagage(arbre, nb_etapes)` retire donc **nb\_etapes** couches successives de feuilles, et
supprime exactement les branches latérales de longueur inférieure ou égale à `nb_etapes`.

Intérêt astronomique. L'arbre couvrant minimal relie toutes les galaxies, y compris celles qui ne
sont que du bruit de fond autour du filament : la figure 5(a) montre le filament principal hérissé
de « radicules » courtes, qui sont autant de galaxies isolées raccrochées au squelette par une arête
unique. Chaque tour d'élagage rase une couche de ces radicules. Le filament, lui, n'est entamé qu'à
son extrémité : un sommet intérieur du filament a pour successeur le sommet suivant du filament, qui
ne disparaît pas tant qu'il en reste un plus loin; seul le sommet terminal, qui n'a aucun successeur,
est retiré — un par tour, ce qui est négligeable devant la longueur du filament. Au bout de quelques
tours, il ne reste que le squelette : c'est exactement le passage de la figure 5(a) à la figure 5(b), où
la ligne continue qui joint les deux amas apparaît nettement, débarrassée de ses excroissances. $\square$

en gris : la seule radicule survivante,
celle de longueur $2$; elle disparaît
au tour suivant. L'extrémité droite
du squelette a été rognée d'un sommet

(a) arbre brut : squelette + radicules (b) après `elagage(arbre, 1)`

**Figure 8** – Effet d'un tour d'élagage. Les flèches vont d'une galaxie vers sa prédécesseure. Un
tour supprime toutes les galaxies sans successeur (les extrémités de radicules); les radicules de
longueur $2$ perdent leur extrémité et sont éliminées au tour suivant. Le squelette n'est entamé qu'à
son extrémité droite, seul de ses sommets à n'avoir aucun successeur : il perd un sommet par tour,
contre une radicule entière.

**Commentaire du correcteur.** L'énoncé demande de décrire brièvement — deux temps suffisent :
ce que fait un tour (retrait des sommets sans successeur), puis ce qu'apportent `nb_etapes` tours
(retrait des branches courtes). L'erreur d'interprétation la plus tentante est de dire qu'on supprime
les sommets sans prédécesseur : dans le dictionnaire `arbre`, les clefs sont les galaxies qui ont un
prédécesseur, et c'est l'absence de successeur — donc l'absence de la galaxie parmi les valeurs — qui
déclenche la suppression. Un mot enfin sur ce que la fonction ne fait pas, et qui prépare la Q33 : elle
n'a aucun critère de distance, elle ne coupe donc jamais une arête longue, si bien que l'amas isolé

du coin supérieur gauche de la figure 5 reste accroché au filament. C'est exactement le manque que
comble la sous-partie IV.5.
### Q33

**Stratégie.** Deux parcours de l'arbre : le premier pour calculer la longueur moyenne $\ell_{m}$ des liaisons,
le second pour ne conserver que les liaisons de longueur au plus $\alpha\ell_{m}$. La longueur d'une liaison
$y$ mo $\rightarrow$ difi `a` e `r` r `br` au `e[` cu `y` n`]` asergluitmdenants: olanmcoantsrticreuidt'daodnjaccuenncdeic:tcio'ensnta `G` ir `[` e `y]` n `[` eu `ar` f. `bre[y]]`. L'énoncé impose de ne

**Rédaction.**
```
def separation(G, arbre, alpha):
"""G : matrice d'adjacence du graphe des galaxies (poids des aretes) ;
arbre : dictionnaire {galaxie : sa predecesseure}, deja elague ;
alpha : coefficient reel positif choisi par l'astronome.
Renvoie un NOUVEAU dictionnaire de predecesseurs, obtenu en evincant les
galaxies dont la liaison a leur predecesseure depasse alpha * lm, ou lm est
la longueur moyenne des liaisons. Les arguments sont inchanges."""
# --- premier parcours : longueur moyenne des liaisons de l'arbre
somme = 0
n = 0
for y in arbre:
somme = somme + G[y][arbre[y]]
n = n + 1
if n == 0: # arbre vide : rien a separer
return {}
lm = somme / n
# --- second parcours : on ne garde que les liaisons assez courtes
resultat = {}
for y in arbre:
if G[y][arbre[y]] <= alpha * lm:
resultat[y] = arbre[y]
return resultat
```
Correction. Le dictionnaire renvoyé est bien un dictionnaire de prédécesseurs : ses clefs sont un sousensemble de celles de arbre, et chaque valeur est le prédécesseur inchangé de la clef. Supprimer une
entrée revient à couper l'arête correspondante, ce qui scinde l'arbre en deux composantes connexes;
en coupant toutes les liaisons plus longues que $\alpha\ell_{m}$, on sépare les groupes que seule une liaison anormalement longue reliait — l'amas isolé de la figure 5, précisément. Aucun argument n'est modifié :
ni `G`, ni `arbre` (parcouru en lecture seule), ni `alpha`.

Coût. Deux parcours de `arbre`, chaque itération étant à coût constant (deux accès de dictionnaire
et un accès dans une liste de listes) : $\Theta(n)$ avec $n =$ `len(arbre)`. $\square$

**Remarque.** Les coefficients de `G` sont, d'après la sous-partie IV.2, des carrés de distances. La
fonction ci-dessus compare donc des carrés à la moyenne des carrés, ce qui est la seule lecture
possible avec les données dont elle dispose et reste un critère de séparation cohérent (la comparaison
porte sur des grandeurs homogènes entre elles). Si l'astronome veut raisonner sur les longueurs ellesmêmes, il suffit de remplacer partout G[y][arbre[y]] par G[y][arbre[y]]0.5 : la structure de
la fonction est inchangée, seule la valeur empirique de $\alpha$ est à recalibrer.

**Commentaire du correcteur.** Trois exigences explicites dans l'énoncé, chacune sanctionnable
si elle est manquée. (i) « Les arguments ne doivent pas être modifiés » : supprimer des clefs de
`arbre` avec `del` serait faux, et supprimer des clefs pendant qu'on parcourt le dictionnaire lèverait en
plus une erreur d'exécution. (ii) $\ell_{m}$ est la longueur moyenne, donc la somme divisée par le nombre
de liaisons $n =$ `len(arbre)` — et non par le nombre de galaxies, qui vaut $n + 1$ en comptant la
racine. (iii) Le critère porte sur la comparaison à $\alpha\ell_{m}$ et non à $\ell_{m}$ : avec $\alpha = 5$, comme dans la
figure 1, on ne coupe qu'une liaison cinq fois plus longue que la moyenne, c'est-à-dire franchement
anormale. Il faut donc calculer $\ell_{m}$ avant de filtrer : un unique parcours qui filtrerait au fur et à
mesure comparerait à une moyenne partielle, ce qui n'a pas de sens.

**FIN**
