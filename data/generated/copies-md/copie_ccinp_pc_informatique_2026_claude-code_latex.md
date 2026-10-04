# Copie — Informatique

CCINP, session 2026 — filière PC, épreuve PC5IN (mutualisée avec e3a-Polytech)
Autour de l'astro-informatique

**Avertissement.** Le rapport du jury de la session 2026 n'est pas encore publié (parution attendue à
l'automne 2026). Ce document a été rédigé à partir du seul énoncé et du programme officiel d'informatique du tronc commun (filières MP, PC, PSI, PT, arrêté de 2021). Les blocs « Commentaire du
correcteur » signalent les pièges intrinsèques de chaque question; ils ne rapportent aucune statistique
ni aucune remarque de jury.

**Thème et fil directeur.** Le sujet parcourt la chaîne de traitement des données du Sloan Digital
Sky Survey : on interroge d'abord la base relationnelle qui recense photographies et spectres (partie
I), on classe ensuite trois millions de spectres de galaxies sans étiquette au moyen des $k$-moyennes
(partie II), on classe des spectres d'étoiles avec étiquettes au moyen des $k$ plus proches voisins (partie
III), et l'on termine par la structure à grande échelle de l'Univers, ramenée à un arbre couvrant de
poids minimal que l'on élague (partie IV). Les quatre parties sont indépendantes et mobilisent,
dans l'ordre, les quatre blocs du programme : bases de données et SQL, $k$-moyennes (apprentissage
non supervisé), $k$ plus proches voisins et matrice de confusion (apprentissage supervisé), graphes
pondérés et preuve d'algorithme (variant, invariant, complexité).

**Carte stratégique.** Trente-trois questions en trois heures, sans calculatrice, sur un Document
Réponse à compléter. La structure du sujet impose trois choix de conduite.
— Ordre de traitement conseillé : partie I (cinq questions, deux calculs d'ordre de grandeur et trois
requêtes — les points les plus rapides du sujet), puis partie III (huit questions dont une seule
demande d'écrire du code : c'est de la lecture de programme), puis partie II (neuf questions, du
code court mais qui s'enchaîne), et enfin la partie IV (onze questions, la plus longue et la seule
qui demande des preuves).
— L'annexe est une contrainte, pas un rappel. Le sujet interdit explicitement `min`, `max`, `.sort()` et,
plus généralement, toute fonction préimplémentée qui trivialiserait une question. Tout minimum,
tout maximum, toute recherche d'appartenance dans une liste doit donc être programmé à la
main (questions 9, 21, 28, 31). C'est la contrainte la plus facile à oublier et la plus coûteuse.
— Les questions charnières sont celles où l'on peut perdre plusieurs points d'un coup : Q11 (deux
complexités à comparer), Q13 et Q14 (le chaînage des fonctions fournies), Q20 (défauts d'un
script), Q29 et Q30 (variant puis complexité globale), Q31 (la complexité $O(n)$ est exigée par
l'énoncé) et Q33. L'énoncé rappelle enfin que « la réponse ne doit pas se limiter à la rédaction
de l'algorithme sans explication » : un code juste mais muet est incomplet.

**Note de lecture.** Le graphe-jouet à sept sommets de la question 23 figure uniquement sur le
Document Réponse, qui n'accompagne pas l'énoncé de 16 pages. Il n'est donc pas reproductible ici :
les questions 23 et 24 sont traitées, sous la forme exacte attendue, sur le seul graphe pondéré que le
sujet fournit (figure 2 de l'énoncé). Le point est signalé à sa place.

## Partie I — Interrogation d'une base de données astronomiques

**Question 1**

**Stratégie.** Un codage sur $n$ bits distingue exactement $2^{n}$ valeurs : on cherche le plus petit $n$
tel que $2^{n} \geqslant 256$. La taille de l'image s'en déduit en multipliant par le nombre de pixels, la matrice
étant stockée pixel par pixel.
**Rédaction.** Un mot de $n$ bits prend $2^{n}$ valeurs distinctes; il faut donc $2^{n} \geqslant 256 = 2^{8}$, soit
$n \geqslant 8$. Le nombre minimal de bits est

$8$ bits $= 1$ octet par pixel

La photographie compte $2048 \times 1489$ pixels, chacun sur un octet :

$2048 \times 1489 = 2 \times 1024 \times 1489 = 2978 \times 1024 = 3049472$ octets$.$

Soit, selon la convention employée,

$3049472$ octets $\simeq 3,0$ Mo $($ ou $2978$ Kio $\simeq 2,9$ Mio$)$

c'est-à-dire environ **3 Mo** à l'unité près. $\square$

**Commentaire du correcteur.** Trois pièges. D'abord $256$ valeurs, ce n'est pas $255$ : les entiers
de $0$ à $255$ sont bien $256$, et $2^{8} = 256$ tombe juste — répondre $9$ bits, c'est n'avoir pas vu l'égalité.
Ensuite l'énoncé demande la taille en mégaoctets, donc un passage explicite des bits aux octets :
oublier la division par $8$ donne un facteur $8$ d'erreur. Enfin, sans calculatrice, le produit se mène
en repérant $2048 = 2 \times 1024$, ce qui donne la réponse en kibioctets sans poser la multiplication.
Les deux conventions (Mo décimal, $10^{6}$ octets, et Mio binaire, $2^{20}$ octets) conduisent ici au même
arrondi; le signaler en une phrase vaut mieux que de trancher en silence.

**Question 2**

**Stratégie.** Il faut compter les longueurs d'onde échantillonnées — un décompte de points d'une
subdivision régulière, où le « $+1$ » est la seule difficulté — puis multiplier par la taille d'un flottant.
**Rédaction.** Les longueurs d'onde vont de $380$ à $920$ nm par pas de $0,1$ nm. L'intervalle mesure
$920 - 380 = 540$ nm, soit $540/0,1 = 5400$ pas, donc

$5400 + 1 = 5401$ valeurs d'intensité

(les deux bornes étant relevées). Chaque valeur est un flottant sur $64$ bits, soit $8$ octets :

$5401 \times 8 = 43208$ octets$.$

Un spectre occupe $43208$ octets $\simeq 43$ ko $(\simeq 42$ Kio$)$

Un spectre est donc environ $70$ fois plus léger qu'une photographie. $\square$

**Commentaire du correcteur.** L'erreur de barrière (ou « erreur du poteau de clôture ») est
ici la faute type : $5400$ intervalles mais $5401$ points. Elle ne change pas l'arrondi au kilooctet près
— $43200$ octets donnent aussi $43$ ko — mais le raisonnement, lui, est faux, et c'est le raisonnement
qui est noté. Second point : l'énoncé précise que l'on ne stocke que les intensités, en succession;
les longueurs d'onde sont implicites puisque la grille est régulière. Vouloir stocker aussi les abscisses
doublerait la taille et répondrait à une autre question.

**PhotoObj** — objets vus sur les photographies
objID (int, clef primaire)
ra, dec (float) : direction dans le ciel
z (float) : magnitude en bande $z$

bestObdjeIdux clefs étrangères vers `PhotoObj.obj` ta `I` r `D` getObjId

**SpecObj** — spectres pris par le spectrographe
SpecObjId (int, clef primaire)
bestObjId (int) : meilleure photo de l'objet
targetObjId (int) : photo qui a déclenché le spectre
class (str) : 'STAR' ou 'GALAXY'
z (float) : redshift

**Figure 1** – Schéma des deux relations de la partie I. Le même attribut `z` désigne une magnitude
dans `PhotoObj` et un redshift dans `SpecObj` : toute requête qui joint les deux tables doit qualifier
ses `z`.

**Question 3**

**Stratégie.** Les deux attributs comparés, `bestObjId` et `targetObjId`, appartiennent à la même
table : aucune jointure n'est nécessaire, une sélection suivie d'un agrégat `COUNT` suffit.

**Rédaction.**

`SELECT COUNT(*)`
`FROM SpecObj`
`WHERE bestObjId = targetObjId;`

La clause `WHERE` retient les spectres pour lesquels la meilleure photographie connue de l'objet est
précisément celle qui avait servi de cible; `COUNT(*)` en compte les lignes. $\square$

**Commentaire du correcteur.** Deux réflexes à ne pas déclencher. Une jointure avec `PhotoObj`
n'apporte rien : les deux identifiants sont déjà dans `SpecObj`, et la jointure ne ferait qu'alourdir la
requête. Un `DISTINCT` n'apporte rien non plus : `SpecObjId` est clef primaire, chaque ligne est un
spectre distinct, et l'énoncé demande de compter les spectres, pas les objets. Enfin, on compte des
lignes, donc `COUNT(*)`; `COUNT(bestObjId)` serait accepté mais compte, en toute rigueur, les valeurs
de cet attribut.

**Question 4**

**Stratégie.** On regroupe les spectres par objet photographique via l'attribut `bestObjId`, on
compte par groupe, on filtre les groupes avec `HAVING` — le filtre porte sur un agrégat, donc pas sur
`WHERE` — et on ordonne par effectif décroissant.

**Rédaction.**
```
SELECT PhotoObj.objID, COUNT(*) AS nb_spectres
FROM PhotoObj JOIN SpecObj ON SpecObj.bestObjId = PhotoObj.objID
GROUP BY PhotoObj.objID
HAVING COUNT(*) >= 2
ORDER BY nb_spectres DESC;
```
L'équi-jointure associe à chaque objet photographique les spectres dont il est la meilleure photographie; GROUP BY forme un groupe par objet, COUNT() donne son nombre de spectres, HAVING élimine

les objets qui n'en ont qu'un, et `ORDER BY ... DESC` trie du plus riche au plus pauvre. $\square$

**Commentaire du correcteur.** La faute classique est d'écrire `WHERE COUNT(*) >= 2` :
la clause `WHERE` s'applique aux lignes avant regroupement, quand l'agrégat n'existe pas encore; seul HAVING filtre après GROUP BY. Autre point de vigilance : « au moins deux »
se traduit par $\geqslant 2$, pas par $> 2$. On peut se passer de la jointure et écrire directement
`SELECT bestObjId, COUNT(*) ... FROM SpecObj GROUP BY bestObjId ...` ; c'est plus économique, mais l'énoncé demande les identifiants « tels que stockés dans la table PhotoObj », et la
jointure garantit que l'objet y figure effectivement.

**Question 5**

**Stratégie.** Les quatre colonnes demandées sont réparties sur les deux tables : l'identifiant, l'ascension droite et la déclinaison viennent de PhotoObj, le redshift de SpecObj. Il faut donc joindre,
et la consigne « on utilisera la meilleure observation photographique associée à un spectre » impose
la clef de jointure : `bestObjId`.

**Rédaction.**
```
SELECT PhotoObj.objID, PhotoObj.ra, PhotoObj.dec, SpecObj.z
FROM PhotoObj JOIN SpecObj ON SpecObj.bestObjId = PhotoObj.objID
WHERE SpecObj.class = 'GALAXY'
AND PhotoObj.z < 17
AND PhotoObj.ra >= 100 AND PhotoObj.ra <= 250;
```
Chaque ligne du résultat décrit un spectre de galaxie : position issue de sa meilleure photographie,
redshift issu du spectre. $\square$

**Commentaire du correcteur.** Le piège est nommé par l'énoncé lui-même : l'attribut `z` existe
dans les deux tables et n'y désigne pas la même grandeur. C'est `PhotoObj.z` qu'il faut comparer à
$17$ (magnitude infrarouge) et `SpecObj.z` qu'il faut afficher (redshift). Une requête qui ne qualifie pas
ses `z` est soit ambiguë — un moteur SQL la rejette —, soit fausse. Deux détails : l'opérateur `BETWEEN`
ne figure pas dans la liste des opérateurs du programme, on écrit donc deux comparaisons reliées
par `AND`; et l'on ne met pas de `DISTINCT`, car une galaxie observée deux fois donne deux spectres,
donc deux redshifts, donc légitimement deux lignes.
## Partie II — Classification de spectres de galaxies

**Question 6**

**Stratégie.** La question porte sur le cours (algorithme des $k$-moyennes, apprentissage non supervisé). On décrit le but, la boucle à deux temps, le critère d'arrêt, et l'on répond explicitement à la
sous-question sur $k$.
**Rédaction.** L'algorithme des $k$-moyennes est une méthode de classification non supervisée : les
données ne portent aucune étiquette, et l'on cherche à les répartir en groupes homogènes au sens
d'une distance. Le paramètre $k$ est

$k =$ le nombre de groupes (donc de centroïdes) que l'on impose a priori

Il est choisi par l'utilisateur avant l'exécution : l'algorithme ne le découvre pas.
Le déroulement est le suivant :
1. initialisation : on choisit $k$ centroïdes de départ, par exemple $k$ des données tirées au hasard;
2. affectation : chaque donnée est rattachée au centroïde dont elle est la plus proche, ce qui définit
une partition en $k$ groupes;

3. mise à jour : chaque centroïde est remplacé par le barycentre (la moyenne) des données de son
groupe;
4. on répète les étapes 2 et 3 jusqu'à stabilisation, c'est-à-dire jusqu'à ce que la partition ne change
plus d'une itération à la suivante.
L'algorithme s'arrête toujours — chaque itération fait décroître l'inertie intra-classe et les partitions
possibles sont en nombre fini, la démonstration n'étant pas exigible — mais le point atteint n'est en
général qu'un minimum local, et il dépend de l'initialisation. $\square$

**Commentaire du correcteur.** Il faut répondre aux deux demandes : ce qu'est l'algorithme,
et ce qu'est $k$. La confusion la plus fréquente est avec les $k$ plus proches voisins de la partie III, où
$k$ est un nombre de voisins et où les données sont étiquetées : ici $k$ est un nombre de groupes et
rien n'est étiqueté. Deux formulations à éviter : dire que l'algorithme « trouve le nombre optimal
de groupes » (c'est exactement ce qu'il ne fait pas, d'où la sous-partie II.4) et dire qu'il « converge
vers la meilleure partition » (le minimum atteint est local, le programme le souligne).

(a) affectation (b) mise à jour

**Figure 2** – Une itération des $k$-moyennes pour $k = 2$. (a) Chaque spectre (disque) est rattaché
au centroïde (croix) le plus proche; la frontière en tirets est l'ensemble des points équidistants des
deux centroïdes. (b) Chaque centroïde est déplacé au barycentre de son groupe (flèches grises). On
recommence tant que la partition change.

**Question 7**

**Stratégie.** Traduction directe de la formule : une accumulation des carrés des écarts dans une
boucle indexée, une division par $N$, une racine carrée obtenue par l'exposant $0,5$ — comme le fait
l'énoncé lui-même dans `distance2`.

**Rédaction.**

`def distance(S1, S2):`
```
# S1 et S2 : listes de N flottants de meme longueur.
# Renvoie la distance quadratique moyenne entre les deux spectres.
N = len(S1)
somme = 0
for i in range(N):
somme = somme + (S1[i] - S2[i]) ** 2
return (somme / N) ** 0.5
```
La boucle accumule $\sum_{i=0}^{N-1}(S_{1,i} - S_{2,i})^{2}$, la dernière ligne divise par $N$ et prend la racine. Le coût
est $\Theta(N)$. $\square$

**Commentaire du correcteur.** Trois vérifications avant $\surd$ d ourner la page : la division par $N$
$\frac{e t}{N}$
est sous la racine (une division après la racine donnerait $d/$ ); l'indice court de $0$ à $N - 1$, ce
que réalise `range(N)`; et le carré s'écrit `**2` et non `^2`, qui en Python est un « ou exclusif » bit à

bit et ne provoque aucune erreur visible sur des entiers. Écrire `somme ** 0.5` plutôt que d'importer
`math.sqrt` évite d'avoir à documenter un module, comme l'exige l'annexe.

**Question 8**

**Stratégie.** On parcourt les indices — et non les valeurs, puisque c'est l'indice qui est demandé
— et l'on teste les deux listes en parallèle. Le « soit ...soit ...» de l'énoncé est un **ou** inclusif : un
indice où les deux valeurs manquent est bien sûr à rejeter.

**Rédaction.**
```
def positions_a_rejeter(S1, S2):
# S1 et S2 : listes de meme longueur, contenant des flottants ou None.
# Renvoie la liste croissante des indices ou l'une des deux vaut None.
rejet = []
for i in range(len(S1)):
if S1[i] is None or S2[i] is None:
rejet.append(i)
return rejet
```
La liste renvoyée est strictement croissante et sans répétition, puisque chaque indice n'est examiné
qu'une fois. Le coût est $\Theta(N)$. $\square$

**Commentaire du correcteur.** La faute d'écriture à éviter est `if S1[i] or S2[i] is None`,
qui teste la valeur de vérité de `S1[i]` : elle rejetterait toute intensité nulle et accepterait les `None` de
`S1`. Il faut deux tests complets. On peut écrire `== None` au lieu de `is None`; les deux fonctionnent,
`is` étant le test d'identité, plus sûr. Enfin les deux propriétés établies ici — indices croissants, sans
doublon — sont exactement ce dont les fonctions `distance2` et `distance3` ont besoin pour que leur
$m = N - r$ compte réellement les positions conservées; c'est le lien avec la question 10.

**Question 9**

**Stratégie.** Recherche séquentielle : on parcourt `L`, on sort dès qu'on trouve. Le test d'appartenance element in L est proscrit par l'annexe pour les listes (seule la présence d'une clef dans un
dictionnaire y figure), et il trivialiserait la question de complexité qui suit.

**Rédaction.**

`def est_absent(element, L):`
```
# Renvoie True si element ne figure pas dans la liste L, False sinon.
for v in L:
if v == element:
return False # trouve : on peut conclure immediatement
return True # parcours complet sans rencontre
```
**Complexité.** Dans le pire des cas — `element` absent de `L` — la boucle effectue les $r =$ `len(L)`
comparaisons, chacune à coût constant :

$C_{pire}(r) = \Theta(r),$ soit une complexité linéaire en $r$

(Dans le meilleur des cas, élément en tête, le coût est constant.) $\square$

**Commentaire du correcteur.** Le `return False` doit être **dans** la boucle et le `return True`
**après** : l'erreur symétrique — mettre le `return True` dans un `else` du `if` — fait conclure dès
la première valeur examinée et donne une fonction fausse qui, sur bien des jeux de tests, semble
marcher. Enfin l'énoncé demande la complexité « dans le pire des cas » : il faut donc nommer ce
pire cas (l'élément absent) et non se contenter d'annoncer $O(r)$.

**Question 10**

**Stratégie.** Un invariant utile doit dire ce que contient l'accumulateur `d` à un instant donné de la
boucle, en fonction du compteur : c'est cette formule qui, prise en $i = N$, donne la valeur cherchée
et donc la correction de la fonction.
**Rédaction.** Dans la fonction `distance2`, notons $A$ l'ensemble des indices contenus dans
`a_rejeter`. La propriété suivante est un invariant de la boucle `for` :

Au début de l'itération de compteur $i,$ `d` $= \sum_{0\leqslant j<i}\bigl(S_{1}[j] - S_{2}[j]\bigr)^{2}$

$j\in/A$

Cet énoncé est bien un invariant utile :
— il est vrai à l'entrée ( $i = 0$) : la somme est vide et `d` vaut $0$;
— il est conservé : l'itération de compteur $i$ ajoute $(S_{1}[i] - S_{2}[i])^{2}$ si et seulement si $i \in/ A$, ce que
réalise le test `est_absent(i, a_rejeter)` ;
— iclodnosnernveélees,réestucltoamtmenes `a` o `_` r `r` ti `e` e `j` ( `e` $i$ `t` $=$ `er` $N$ es)t:u `d` nveaulitstlea dso'imndmiceedsedsecuaxrràésddeeusxédciasrttisncsutsrdtoeu $\left[$ t $0$ e$,$ s $N$ les$-$ p $1$ o $\right]$ si(tci'oensst

ce que renvoie la fonction de la question 8), ces positions sont au nombre de $m = N - r$. Le
retour $($ `d`$/m)^{0,5}$ est donc bien la distance restreinte aux positions valides.
$\square$

**Commentaire du correcteur.** L'énoncé ne demande pas la démonstration mais un invariant «
qui serait utile pour démontrer la correction » : un invariant vrai mais stérile, du type « `d` $\geqslant 0$ » ou «
`d` est un flottant », ne répond pas. Le bon réflexe est d'écrire une égalité qui exprime l'accumulateur
en fonction du compteur, puis de vérifier que sa spécialisation en fin de boucle est exactement le
résultat voulu. Il faut aussi préciser à quel instant l'invariant est évalué (début ou fin d'itération) :
sans cela l'énoncé est ambigu d'un cran d'indice.

**Question 11**

**Stratégie.** On compte les opérations élémentaires ligne à ligne, en n'oubliant pas que `est_absent`
est appelée $N$ fois et coûte elle-même $O(r)$, et que `.copy()` sur une liste de longueur $N$ coûte $\Theta(N)$.
**Rédaction.** Notons $N =$ `len(S1)` et $r =$ `len(a_rejeter)`, avec $0 \leqslant r \leqslant N$.

**Fonction** `distance2`**.** La boucle effectue $N$ tours; chaque tour appelle la fonction `est_absent`, de
coût $O(r)$ dans le pire des cas (question 9), plus un nombre constant d'opérations. De plus, pour les
$N - r$ indices conservés, l'appel parcourt nécessairement `a_rejeter` en entier (l'élément est absent)
et coûte donc exactement $\Theta(r)$. D'où

$C_{2}(N,r) = \Theta(N r)$

Lorsque $r$ est de l'ordre de $N$ — beaucoup de positions rejetées — ce coût vaut $\Theta(N^{2})$ : la fonction
est alors quadratique.
**Fonction** `distance3`**.** Les deux appels à `.copy()` coûtent $\Theta(N)$ chacun; la première boucle
effectue $r$ tours à coût constant; la seconde effectue $N$ tours à coût constant. D'où

$C_{3}(N,r) = \Theta(N + r) = \Theta(N) ($ car $r \leqslant N)$

La fonction est linéaire.
**Comparaison.** `distance3` est asymptotiquement meilleure dès que $r$ n'est pas borné : elle échange
du temps contre de l'espace, en payant $\Theta(N)$ de mémoire supplémentaire pour les deux copies, là
où `distance2` travaille en place. $\square$

**Commentaire du correcteur.** La faute qui coûte la question est de compter la boucle de
`distance2` pour $O(N)$ en oubliant le coût de l'appel imbriqué : l'énoncé demande justement une
complexité « en fonction de $N$ et de $r$ », c'est un avertissement. Sur `distance3`, il faut penser à
compter les copies : les écrire en une ligne ne les rend pas gratuites, la copie d'une liste est linéaire,
comme le rappelle l'annexe du programme. Enfin les deux fonctions ne sont pas optimales : tester
directement `if S1[i] is None or S2[i] is None` donnerait $\Theta(N)$ sans copie ni liste auxiliaire —
l'énoncé le concède d'ailleurs (« pas forcément optimales »).

**Question 12**

**Stratégie.** La fonction `trouve_centroide_le_plus_proche` est fournie : il suffit de l'appliquer
à chaque spectre et d'empiler les indices obtenus, dans l'ordre des spectres — c'est cet ordre qui
donne un sens à `partitionnement[i]`.

**Rédaction.**
```
def produit_partition(spectres, centroides):
# spectres : liste de p spectres ; centroides : liste de k centroides.
# Renvoie la liste des p indices j tels que centroides[j] soit le plus
# proche du spectre correspondant.
partitionnement = []
for S in spectres:
partitionnement.append(trouve_centroide_le_plus_proche(S, centroides))
return partitionnement
```
lfSiosuntrectl `c` i'oe `e` nx `n` e `t` rm `r` e `o` np `i` vle `d` oi `e` ed `s` e.bile'nén `[` o `1` n`,` cé `2` (`,` 5 `1` s`,` pe `1` c`,` tre `0` s`]`, 3: lecsencternotïrdoeïsd,es $S^{1}C,_{1}S,^{3}C,S_{2},^{4}C\rightarrow_{3}$ oc $C$ c $u^{2}$,pe $Sn^{2}$ t $\rightarrow$ les i $Cn^{3}$ d,ic $S$ e $s^{5} 0\rightarrow,1,C2^{1}$ d)e, $\square$ llaa

**Commentaire du correcteur.** L'unique difficulté est le décalage entre les noms $C_{1},C_{2},C_{3}$ de
l'énoncé et les indices $0,1,2$ de la liste Python : l'exemple donné n'est pas une illustration décorative,
c'est le test qui valide ou invalide la réponse. Deuxième point : la liste renvoyée doit avoir exactement
$p$ éléments dans l'ordre de `spectres`; construire un dictionnaire ou trier le résultat casse la convention
posée par l'énoncé, dont toute la partie II dépend.

**Question 13**

**Stratégie.** On enchaîne les briques fournies : `initialise` pour les centroïdes de départ,
`produit_partition` (question 12) pour l'affectation, `calcule_centroides` pour la mise à jour.
Le critère d'arrêt est donné : deux partitions successives identiques, testées par `!=` sur les listes,
opération autorisée par l'annexe.

**Rédaction.**

`def k_moyennes(spectres, k):`
```
# spectres : liste de p spectres ; k : nombre de groupes (k <= p).
# Renvoie (centroides, partitionnement) apres convergence.
centroides = initialise(k, spectres)
partitionnement = produit_partition(spectres, centroides)
ancien = [] # partition de l'iteration precedente
while ancien != partitionnement:
ancien = partitionnement
centroides = calcule_centroides(ancien, spectres) # mise a jour
partitionnement = produit_partition(spectres, centroides)
return centroides, partitionnement
```

Correction de la sortie. À l'arrêt, `ancien` et `partitionnement` sont égales : les centroïdes renvoyés
sont bien les barycentres des groupes décrits par le partitionnement renvoyé, et chaque spectre est
bien rattaché au plus proche de ces centroïdes. Les deux valeurs renvoyées sont donc cohérentes entre
elles, ce qui est exactement la propriété attendue d'un résultat des $k$-moyennes.
Terminaison. L'inertie intra-classe décroît à chaque tour, et strictement dès que la partition
change; une même partition ne peut donc reparaître, et les partitions de $p$ spectres en au plus $k$
groupes sont en nombre fini : la boucle s'arrête (la démonstration de la convergence des $k$-moyennes
n'est pas exigible au programme). $\square$

**Commentaire du correcteur.** Le piège de rédaction est le premier tour de boucle : il faut une
partition « précédente » qui diffère de la première, sinon la boucle ne s'exécute jamais; l'initialiser à la
liste vide règle le problème sans cas particulier. Le piège d'algorithmique est l'ordre des deux étapes :
si l'on recalcule les centroïdes après avoir testé l'égalité, on renvoie des centroïdes qui ne sont plus
les barycentres de la partition renvoyée — les deux sorties se contredisent alors, et toute utilisation
ultérieure (la partie II.4, par exemple) hérite de l'incohérence. Enfin `initialise(k, spectres)`
suppose $k \leqslant p$ : cela mérite une ligne de commentaire, voire une assertion.

**Question 14**

**Stratégie.** L'algorithme décrit est un pelage : on applique les $k$-moyennes avec $k = 10$, on met
de côté le groupe le plus peuplé, on recommence sur ce qui reste. Le test d'arrêt est posé après le
premier passage (étape 4), c'est donc une boucle « faire ...tant que » qu'il faut simuler avec un
drapeau.

**Rédaction.**
```
def groupes_de_spectres(spectres):
# spectres : liste des spectres a classifier.
# Renvoie la liste des groupes extraits (listes de spectres).
groupes = []
restants = spectres.copy() # on ne modifie pas la liste recue
continuer = True
while continuer:
# etapes 1 et 2 : k-moyennes avec k = 10 sur les spectres restants
centroides, partitionnement = k_moyennes(restants, 10)
# etape 3 : on met de cote le groupe majoritaire
principal, reste = principal_et_reste(partitionnement, restants)
groupes.append(principal)
restants = reste
# etape 4 : on continue s'il reste plus de 100 spectres
continuer = len(restants) > 100
return groupes
```
Terminaison. Le groupe majoritaire est non vide (il contient au moins un spectre), donc
`len(restants)` décroît strictement à chaque tour : c'est un variant entier positif, la boucle
s'arrête. Les spectres encore présents à l'arrêt — au plus $100$ — ne sont ajoutés à aucun groupe,
conformément à l'énoncé qui les déclare « perdus ». $\square$

**Commentaire du correcteur.** Trois points de fidélité à l'énoncé. D'abord le test est en fin de
tour : écrire `while len(restants) > 100` en tête change l'algorithme (avec $80$ spectres au départ,
il ne produirait aucun groupe, là où l'énoncé en produit un). Ensuite `k_moyennes` renvoie deux
valeurs : oublier le dépaquetage et passer l'ensemble à `principal_et_reste` est une erreur de type.
Enfin l'appel avec $k = 10$ exige au moins dix spectres disponibles; c'est assuré tant que l'on boucle,
puisqu'on ne reboucle qu'au-delà de $100$ restants, mais pas au tout premier appel — le signaler par
un commentaire est de bonne pratique.

liste `restants` des spectres à classifier

étapes 1 et 2 : $k$-moyennes avec $k = 10$
sur `restants`

étape 3 : extraire le groupe majoritaire,
l'ajouter à `groupes`,
le retirer de `restants` oui

étape 4 :
`len(restants) > 100` ?

non
fin : les $\leqslant 100$ spectres restants
ne sont dans aucun groupe

**Figure 3** – L'algorithme de pelage de la sous-partie II.4 : le test d'arrêt vient après le premier
passage, ce qui impose une boucle « faire ... tant que ».
## Partie III — Classification de spectres stellaires

**Question 15**

**Stratégie.** Question de cours symétrique de la Q6, mais en apprentissage supervisé : on décrit
les données étiquetées, le calcul des distances, la sélection des $k$ plus proches et le vote majoritaire,
puis on répond sur le sens de $k$.
**Rédaction.** L'algorithme des $k$ plus proches voisins est une méthode de classification supervisée :
on dispose d'un ensemble de données déjà étiquetées (ici $7R$ spectres de référence, dont on connaît
le type spectral). Pour classer une donnée nouvelle $S$ :
1. on calcule la distance de $S$ à chacune des données de référence;
2. on retient les $k$ références les plus proches de $S$ ;
3. on attribue à $S$ l'étiquette majoritaire parmi ces $k$ voisins.
$k =$ le nombre de voisins pris en compte dans le vote

Il n'y a pas d'apprentissage préalable : tout le travail se fait au moment de la classification. Un $k$
trop petit rend la décision sensible au bruit (à la limite $k = 1$, une seule référence décide); un $k$ trop
grand fait intervenir des références lointaines et lisse les frontières entre classes. $\square$

**Commentaire du correcteur.** L'énoncé demande d'expliquer « simplement » : la réponse tient
en cinq lignes, et la partie qui rapporte est la précision sur $k$, la même lettre désignant deux choses
très différentes dans les parties II et III. Une confusion à ne pas commettre : les $k$ plus proches
voisins ne construisent pas de groupes, ils attribuent une étiquette existante.

**Question 16**

**Stratégie.** Le vote de l'étape 3 est un décompte brut : il faut montrer qu'un déséquilibre des
effectifs de référence biaise ce décompte, puis appliquer au cas particulier proposé (type O trois fois
plus fourni que le type B, deux types voisins).
**Rédaction.** Le vote majoritaire compte les voisins en nombre, sans corriger par l'effectif de la
classe. Si une classe est sur-représentée parmi les références, elle peuple plus densément l'espace

des spectres, donc elle occupe une part plus grande du voisinage de n'importe quel point : elle
est favorisée mécaniquement. Prendre le même nombre $R$ de références par type rend les densités
comparables et le vote équitable.
Dans le cas proposé, les types O et B sont spectralement proches : les références de ces deux
types se mêlent dans la zone frontière. Si O compte $3R$ références contre $R$ pour B, alors au voisinage
d'une étoile de type B, on trouvera typiquement trois fois plus de références O que de références B
à distance comparable. Parmi les $k$ plus proches, la majorité sera O :

les étoiles B de la zone frontière seraient systématiquement classées O

Le biais est asymétrique — il ne se compense pas en moyenne — et il est d'autant plus fort que les
deux classes sont proches.
Il y a en outre une raison propre à l'implémentation fournie : la ligne 5 calcule $R =$
`len(references)`$//7$ et la ligne 17 retrouve le type d'une référence par $j = i//R$. Ce calcul
**suppose** des blocs de taille identique; avec des effectifs inégaux, il attribue purement et simplement
les références au mauvais type. $\square$

**Commentaire du correcteur.** La question comporte deux demandes (« pourquoi » puis « que
se passerait-il »), et la seconde attend une conclusion concrète : la classe minoritaire disparaît des
prédictions, pas seulement « le résultat est moins bon ». Le second argument, tiré du code lui-même,
n'est pas exigé mais il est exact et vérifiable sur les lignes 5 et 17 : le mentionner montre qu'on a lu
le programme fourni.

(a) 5 B et 3 O $\Rightarrow$ B (b) 6 O et 2 B $\Rightarrow$ O

**Figure 4** – Question 16. L'étoile à classer est l'étoile noire; les carrés blancs sont les références
de type B, les disques noirs celles de type O; le cercle en tirets délimite exactement les $k = 8$ plus
proches voisins. De (a) à (b) on n'a rien changé à l'étoile ni aux références B : on a seulement triplé
le nombre de références O (4 puis 12). Le voisinage se resserre, se remplit de O, et la prédiction
bascule.

**Question 17**

**Stratégie.** Le paramètre `k` de `mystere` n'est fixé nulle part dans le corps de la fonction : sa
valeur est celle passée à l'appel, dans le script principal.
**Rédaction.** La fonction est appelée à la **ligne 26** : `type_spectral = mystere(S, 8)`. Donc

$k = 8,$ valeur lue à la ligne 26

(le paramètre est ensuite utilisé à la ligne 13, `seuil = copie_L[k]`, mais cette ligne ne fixe pas sa
valeur). $\square$

**Commentaire du correcteur.** La question demande explicitement le numéro de ligne : donner
« 8 » sans la ligne, ou citer la ligne 13, ne répond qu'à demi. C'est aussi l'occasion de vérifier la

cohérence : avec $k = 8$ et sept types spectraux, un vote majoritaire peut parfaitement produire une
égalité — ce qui prépare la question 20.

**Question 18**

**Stratégie.** Une ligne par groupe, en disant ce que le bloc fait et non ce qu'il écrit : l'énoncé
interdit la paraphrase.

**Rédaction.**
— **Lignes 1 à 5** : préparation des données de référence — lecture des $7R$ spectres étiquetés, liste
des sept types dans l'ordre conventionnel, et calcul du nombre $R$ de références par type.
— **Lignes 8 à 11** : calcul de la liste `L` des distances du spectre $S$ à chacune des références, dans
l'ordre de la liste `references`.
— **Lignes 12 à 18** : sélection des $k$ références les plus proches (par un seuil lu dans la copie triée
des distances) et décompte, type par type, du nombre de ces voisins.
— **Lignes 19 à 22** : vote majoritaire — on renvoie le type ayant obtenu le plus grand nombre de
voisins.
— **Lignes 24 à 27** : application de la classification à tous les spectres à classer et stockage des
types obtenus dans la liste `classification`.
$\square$

**Commentaire du correcteur.** La consigne « sans paraphraser le code » écarte les formulations
du type « on met `L` dans `copie_L` trié » : il faut nommer la fonction du bloc (sélectionner les $k$ plus
proches, voter). Le seul bloc où la paraphrase guette vraiment est 12–18, parce que le passage par
un seuil est un détour : c'est bien une sélection des $k$ plus proches, l'indexation `copie_L[k]` donnant
la $(k + 1)$-ième plus petite distance.

**Question 19**

**Stratégie.** Une signature complète, c'est le type des paramètres, le type du retour, et la spécification : ce qu'on suppose en entrée, ce qu'on garantit en sortie.

**Rédaction.**
```
mystere(S : list[float], k : int) -> str
```
Entrées. `S` est un spectre à classer, liste de $N$ flottants, échantillonné exactement comme les spectres
de référence (même longueur $N$, mêmes longueurs d'onde); `k` est un entier vérifiant $1 \leqslant k <$
`len(references)` $= 7R$ (l'accès `copie_L[k]` l'exige).
Variables globales utilisées. La fonction lit `references` (liste des $7R$ spectres de référence, groupés par blocs de $R$ dans l'ordre de types_spectraux), types_spectraux et R; ce ne sont pas des
paramètres.
Sortie. Une chaîne de caractères, élément de `types_spectraux`, à savoir le type spectral majoritaire parmi les $k$ références les plus proches de S au sens de la fonction distance; en cas d'égalité,
le premier type de la liste qui atteint le maximum. $\square$

**Commentaire du correcteur.** L'énoncé insiste (« on attend en particulier de spécifier les
données attendues en entrée et ce que renvoie la fonction ») : une simple ligne de types ne suffit pas,
il faut les préconditions. Deux d'entre elles rapportent les points : la contrainte $k < 7R$, imposée
par l'indexation ligne 13, et la dépendance aux variables globales, qui fait que la fonction n'est pas
autonome. Préciser aussi le sort des égalités montre qu'on a lu les lignes 19 à 22.

**Question 20**

**Stratégie.** On cherche des défauts du script, localisables à une ligne : une erreur qui empêche
l'exécution, et une faiblesse de conception qui produit un résultat faux sans rien signaler.

**Rédaction.**
Défaut 1 — ligne 14 : une variable inexistante. La ligne 14 s'écrit
```
resultats = [0] * len(type_spectraux)
```
alors que la liste définie à la ligne 3 s'appelle `types_spectraux` (avec un `s`). Le nom `type_spectraux`
n'est défini nulle part : l'exécution s'interrompt sur une erreur de nom au premier appel de `mystere`,
donc dès la ligne 26. Correction : rétablir `types_spectraux`.
Défaut 2 — lignes 13 et 16 : la sélection des voisins est fragile aux ex æquo. Le seuil vaut
`copie_L[k]`, la $(k + 1)$-ième plus petite distance, et le test de la ligne 16 est une inégalité stricte. Si
plusieurs références sont exactement à la distance seuil, ou si des distances sont égales entre elles, le
nombre de voisins retenus n'est plus $k$ : il est strictement inférieur. Dans le cas extrême où les $k + 1$
plus petites distances sont égales, aucun voisin n'est retenu, `resultats` ne contient que des zéros, le
maximum de la ligne 19 vaut $0$ et la ligne 22 renvoie `"O"` — une réponse arbitraire, rendue sans le
moindre avertissement. Par ailleurs, si l'on appelait `mystere` avec $k \geqslant 7R$, la ligne 13 provoquerait
une erreur d'indice.
Autres points, plus légers. Les lignes 19 à 22 tranchent silencieusement les égalités du vote en
faveur du type d'indice le plus petit (donc O, puis B...), ce qui est un biais réel puisque $k = 8$ pour
sept types. La ligne 5, avec sa division entière, suppose que `len(references)` est un multiple de $7$
et que les références sont rangées par blocs de $R$; sinon la ligne 17 attribue les références au mauvais
type, voire produit un indice hors des bornes ligne 18. Enfin `mystere` dépend des variables globales
`references` et `R` (lignes 9 et 17) au lieu de les recevoir en paramètres. $\square$

**Commentaire du correcteur.** L'énoncé demande « deux défauts en précisant les lignes de
code incriminées » : une critique sans numéro de ligne ne vaut rien ici, et une critique générique («
le code n'est pas optimisé ») encore moins. La faute de frappe de la ligne 14 est le défaut le plus
sûr — elle empêche purement et simplement l'exécution — mais c'est le second type de défaut, celui
qui donne un résultat faux sans erreur visible, que la question cherche : c'est ce qui distingue une
relecture de code d'une relecture d'orthographe.

**Question 21**

**Stratégie.** Le vote fournit déjà les effectifs par type : la proportion de voisins qui ont voté pour
le type gagnant est un indicateur de confiance naturel, compris entre $0$ et $1$. On en profite pour
corriger la ligne 14 et pour remplacer `max`, interdit par l'annexe, par une recherche de maximum
écrite à la main.

**Rédaction.**

`def mystere(S, k):`
```
# Renvoie (type_spectral, confiance), la confiance etant la proportion
# des voisins retenus qui ont vote pour le type renvoye.
L = []
for Sref in references:
L.append(distance(S, Sref))
copie_L = copie_ordonnee(L)
seuil = copie_L[k]
resultats = [0] * len(types_spectraux) # ligne 14 corrigee
total = 0 # nombre de voisins reellement retenus
```

```
for i in range(len(references)):
if L[i] < seuil:
j = i // R
resultats[j] = resultats[j] + 1
total = total + 1
if total == 0: # cas degenere : toutes les distances egales
return types_spectraux[0], 0.0
imax = 0 # recherche du maximum sans utiliser max()
for i in range(len(resultats)):
if resultats[i] > resultats[imax]:
imax = i
return types_spectraux[imax], resultats[imax] / total
```
La confiance vaut $1$ quand les voisins retenus sont unanimes, et elle est d'autant plus faible qu'ils
se dispersent sur plusieurs types (avec $k = 8$ voisins pour sept types, elle ne peut pas descendre audessous de $2/8$). Une confiance faible signale une étoile située à la frontière entre deux types, ou un
spectre atypique : l'astronome peut alors demander une vérification humaine plutôt que d'accepter
l'étiquette.
Variante. On peut affiner en pondérant les voisins par l'inverse de leur distance, ou renvoyer la
liste complète `resultats` pour donner les seconds choix; le principe — rendre au vote son score, et
pas seulement son vainqueur — est le même. $\square$

**Commentaire du correcteur.** La réponse doit rester une modification de `mystere` : on garde
sa structure et l'on ajoute le score. Deux détails décident de la qualité de la copie. D'abord diviser
par le nombre de voisins effectivement retenus, et non par $k$ : le défaut relevé à la question 20 fait
que les deux peuvent différer. Ensuite se souvenir que `max` est proscrit par l'annexe du sujet — la
recherche de maximum en quatre lignes, avec un indice de meilleur candidat, est la forme attendue.
On notera que le choix d'un maximum strict conserve le comportement d'origine en cas d'égalité (le
premier type de la liste l'emporte).

**Question 22**

**Stratégie.** Une définition précise (lignes = classes réelles, colonnes = classes prédites), puis
un algorithme en français, sans code, qui parcourt les données étiquetées et incrémente la case
correspondante.
**Rédaction.** Définition. Soit un problème de classification à $c$ classes. La matrice de confusion
est la matrice carrée $M$ de taille $c\times c$ dont le coefficient $M_{ij}$ est le nombre de données dont la classe
réelle est la classe $i$ et à qui l'algorithme a attribué la classe prédite $j$. Les coefficients diagonaux
$M_{ii}$ comptent les prédictions correctes; un coefficient hors diagonale $M_{ij}$ ( $i /= j$) mesure la tendance
de l'algorithme à confondre la classe $i$ avec la classe $j$. La somme de la ligne $i$ est l'effectif réel de
lbaonclnaessseré $i$ p,olnasseosmesmte $\bigl($ de t $M$ ous $\bigr)/$ le $\bigl($ s coe $M$ fficie $\bigr)$ n. ts est le nombre de données testées, et la proportion de
$\sum_{i} ii \sum_{i,j} ij$

Algorithme, en langage naturel.
1. Créer une matrice $M$ de $7 \times 7$ cases, toutes initialisées à zéro (sept types spectraux O, B, A, F,
G, K, M, dans l'ordre de `types_spectraux`).
2. Pour chaque spectre de référence, d'indice $i$ dans la liste `references` :
(a) son type réel est celui d'indice $i//R$, puisque les références sont rangées par blocs de $R$;
(b) lui appliquer l'algorithme des $k$ plus proches voisins pour obtenir un type prédit, en excluant
du calcul le spectre lui-même ;
(c) ajouter $1$ à la case de $M$ située à la ligne du type réel et à la colonne du type prédit.
3. Renvoyer $M$.
Précision indispensable au point 2(b). Si l'on classait un spectre de référence sans l'exclure des

références, il serait à distance nulle de lui-même, donc toujours son propre plus proche voisin : la
matrice obtenue serait optimiste et ne mesurerait plus rien. On procède donc par validation croisée
un-contre-tous : on retire temporairement le spectre étudié de l'ensemble des références (ou, ce qui
revient au même, on ignore la distance nulle qui le concerne) avant de voter. $\square$

**Commentaire du correcteur.** Deux exigences distinctes : définir, puis proposer un algorithme
— et l'énoncé précise « en langage naturel », donc une réponse en Python ne répond pas à la
consigne. La convention lignes/colonnes doit être annoncée explicitement, sans quoi la matrice n'est
pas lisible; peu importe laquelle, pourvu qu'elle soit dite. Le point qui distingue vraiment les copies
est l'exclusion du spectre testé : c'est précisément parce qu'on calcule la matrice « pour les spectres
de référence » que la question se pose.

type **prédit**
O B A F G K M
O $M01$ : étoiles réellement de type O
$\frac{M00M01}{M11} c^{lassées}$ à $t^{ort} e^{n} t^{ype}$ B

B
$é_{r} \frac{M22}{M33}$
**le** A
ep F
ytG diagonale : prédictions correctes
$\frac{M44}{M55}$ (une bonne matrice y concentre tout)

K
M $M66$

**Figure 5** – Structure de la matrice de confusion des sept types spectraux. Les types voisins par
la température (O et B, K et M) donnent les coefficients hors diagonale les plus grands — c'est le
phénomène que décrit la question 16.
## Partie IV — Reconnaissance des filaments galactiques

**Question 23**

**Remarque préliminaire.** Le graphe-jouet à sept sommets sur lequel porte cette question figure
uniquement sur le Document Réponse, qui n'accompagne pas l'énoncé de $16$ pages : ses arêtes et leurs
pondérations ne sont pas reproductibles ici. Plutôt que d'inventer un graphe, on traite la question
dans sa forme exacte — ordre d'ajout des sommets, dessin de l'arbre, somme des pondérations —
sur le seul graphe pondéré fourni par l'énoncé, celui de la **figure 2**, et l'on démarre bien du sommet
**D** comme demandé.
**Stratégie.** On déroule l'algorithme glouton décrit par l'énoncé : à chaque étape, parmi les arêtes
reliant un sommet déjà dans l'arbre à un sommet extérieur, on choisit la plus légère, et l'on ajoute
le sommet extérieur correspondant. On tient un tableau des distances de chaque sommet extérieur
à l'arbre pour éviter les oublis.
**Rédaction.** Le graphe de la figure 2 est complet à cinq sommets, de pondérations
$AB = 4, AC = 1, AD = 5, AE = 3, BC = 4,$
$BD = 6, BE = 2, CD = 7, CE = 6, DE = 6.$
Départ en $D$ ; à chaque étape on souligne le minimum de la ligne.

Arbre courant Distances à l'arbre des sommets extérieurs Arête Ajout
$\left\{DDD\},,AA,\}C\} ABB ::: 5mmiinnB\left(64:,,446\right) ==C44: 7CE E:: mm:ii6nn\left(73,,16\right) == 13 E : min(6,3) = 3 DAACEA === 135 ACE$

$\left\{D,A,C,E\} B : min(4,4,2) = 2 EB = 2 B$

Ordre d'ajout des sommets : $D - A - C - E - B$

L'arbre couvrant obtenu a pour arêtes $DA$, $AC$, $AE$ et $EB$ (figure ci-dessous), soit $N -1 = 4$ arêtes
pour $N = 5$ sommets, et

somme des pondérations $= 5 + 1 + 3 + 2 = 11$

$\square$

O5

4 B $O_{3}$ B
C C
6 4 1
1
7 6 2 A 2 A $O^{2}$
5 3 5 3
D 6 $O^{1}$ D
E E $O_{4}$

(a) le graphe de la figure 2 (b) arbre couvrant, départ en D

**Figure 6** – Question 23. À gauche le graphe pondéré complet; à droite l'arbre couvrant de poids
minimal construit depuis $D$, les cercles numérotés donnant l'ordre d'ajout des sommets ( $D - A -$
$C - E - B$). Poids total $5 + 1 + 3 + 2 = 11$.

**Commentaire du correcteur.** Deux erreurs guettent. La première est de choisir, à chaque
étape, l'arête la plus légère du graphe entier au lieu de la plus légère parmi celles qui sortent de
l'arbre déjà construit : on obtiendrait alors un ensemble d'arêtes qui n'est pas connexe (ici on
prendrait $AC = 1$, puis $BE = 2$, deux composantes séparées). La seconde est d'oublier de mettre à
jour les distances après chaque ajout : c'est parce que l'ajout de $A$ ramène $C$ de $7$ à $1$ que $C$ passe
devant $E$. Le tableau ci-dessus, tenu colonne par colonne, est la présentation qui évite les deux fautes
— et c'est exactement la structure du dictionnaire **dist** de la sous-partie IV.3.

**Question 24**

**Remarque préliminaire.** Le sommet F appartient au graphe à sept sommets du Document
Réponse, absent de l'énoncé (voir la question 23). On applique donc à nouveau la procédure sur le
graphe de la figure 2, en repartant d'un autre sommet, $C$, ce qui pose exactement la même question :
que change le choix du sommet de départ?
**Stratégie.** On déroule la même construction depuis $C$, on compare arête par arête à celle de la
question 23, puis on explique le résultat par un argument général sur l'unicité de l'arbre couvrant
de poids minimal.
**Rédaction.** Départ en $C$ :

Arbre courant Distances à l'arbre des sommets extérieurs Arête Ajout
$\left\{CCC,,\}AA\},E\} ABB ::: 1mmiinnB\left(44:,,444,)2=D=4:27DDE: m::im6n(in7,(55,)6=) =5 5E : min(6,3) = 3 ECAEAB === 132 BAE$

$\left\{C,A,E,B\} D : min(5,6,6\right) = 5 AD = 5 D$

Ordre d'ajout : $C - A - E - B - D,$ arbre $\{CA,AE,EB,AD\},$ somme $= 1 + 3 + 2 + 5 = 11$

Commentaire. L'ordre d'ajout des sommets a changé, mais l'arbre obtenu est le même — mêmes
quatre arêtes, même poids total $11$ — et c'est aussi celui que l'énoncé construit en partant de $E$
(ordre $E-B-A-C-D$). Le sommet de départ ne change donc que la chronologie de la construction,
pas son résultat.
Ce n'est pas un hasard : dès que l'arbre couvrant de poids minimal est unique, tout algorithme qui
construit un arbre couvrant de poids minimal construit celui-là, quel que soit son point de départ. Or
l'unicité est garantie lorsque les arêtes ont des poids deux à deux distincts, ce qui, dit l'énoncé, sera
le cas pour les galaxies. Démontrons-le : supposons deux arbres couvrants de poids minimal distincts
$T_{1} /= T_{2}$, et soit $e$ l'arête de poids minimal parmi celles qui appartiennent à l'un et pas à l'autre —
disons $e \in T_{1} \backslash T_{2}$. Le graphe $T_{2} + e$ contient un unique cycle, lequel n'est pas entièrement contenu
dans $T_{1}$ (un arbre est acyclique) : il contient donc une arête $f \in/ T_{1}$, avec $f \in T_{2}$. Par minimalité
de $e$ dans la différence symétrique et parce que tous les poids sont distincts, $w(f) > w(e)$. Alors
$T_{2} + e- f$ est encore un arbre couvrant, de poids $w(T_{2}) + w(e) - w(f) < w(T_{2})$ : contradiction avec
la minimalité de $T_{2}$. D'où l'unicité. $\square$

**Commentaire du correcteur.** La question ne se réduit pas au recalcul : le mot « commenter »
attend la conclusion sur l'indépendance vis-à-vis du sommet de départ. Deux pièges de formulation.
Dire que « l'arbre est toujours le même » sans condition est faux : l'énoncé donne lui-même le contreexemple du graphe à arêtes toutes de même poids. Et dire que « les poids distincts sont nécessaires
à l'unicité » l'est aussi : c'est une condition suffisante, non nécessaire — le graphe de la figure 2
comporte deux arêtes de poids $4$ et trois de poids $6$, et son arbre couvrant minimal est pourtant
unique.

**Question 25**

**Stratégie.** Traduction directe de la formule $p_{ij}$, en accédant aux trois composantes de chaque
triplet par leur indice. On ne prend pas la racine : le poids est, par définition de l'énoncé, le carré
de la distance euclidienne.

**Rédaction.**

`def poids(coords, i, j):`
```
# coords : liste de triplets (x, y, z) ; i, j : indices de deux galaxies.
# Renvoie le carre de la distance euclidienne entre les galaxies i et j.
dx = coords[i][0] - coords[j][0]
dy = coords[i][1] - coords[j][1]
dz = coords[i][2] - coords[j][2]
return dx * dx + dy * dy + dz * dz
```
Vérification sur l'exemple de l'énoncé, avec `coords = [(0,1,5), (-1,2,-4), (3,2,5)]` :
`poids(coords, 0, 2)` $= (0 - 3)^{2} + (1 - 2)^{2} + (5 - 5)^{2} = 9 + 1 + 0 = 10,$

conforme au commentaire du sujet. $\square$

**Commentaire du correcteur.** Le seul vrai piège est d'ajouter une racine carrée par réflexe :
l'énoncé pose explicitement le poids comme le carré de la distance, et toute la partie IV en dépend
(question 33 comprise). Travailler avec les carrés est d'ailleurs un bon choix numérique — pas
de racine, donc pas d'arrondi supplémentaire — et il ne change pas l'arbre obtenu, la fonction
$t \mapsto t^{2}$ étant strictement croissante sur $\mathbb{R}^{+}$ : elle préserve l'ordre des longueurs. Le dépaquetage
`x1, y1, z1 = coords[i]` est également correct (il figure à l'annexe du programme).

**Question 26**

**Stratégie.** Deux boucles imbriquées sur les indices, la fonction de la question 25 fournissant
chaque coefficient. On construit chaque ligne dans une liste auxiliaire avant de l'ajouter à la matrice,

pour ne pas créer des lignes partagées en mémoire.

**Rédaction.**

`def matrice_adjacence(coords):`
```
# Renvoie la matrice d'adjacence (liste de listes) du graphe complet
# pondere : M[i][j] = poids de l'arete entre les galaxies i et j.
n = len(coords)
M = []
for i in range(n):
ligne = []
for j in range(n):
ligne.append(poids(coords, i, j))
M.append(ligne)
return M
```
La matrice obtenue est symétrique ( $M_{ij} = M_{ji}$) et de diagonale nulle ( $M_{ii} = 0$); le graphe étant
complet, tout coefficient hors diagonale est un poids d'arête effectif. Le coût est $\Theta(N^{2})$ en temps
comme en espace. $\square$

**Commentaire du correcteur.** Deux remarques valorisées. D'abord la symétrie : on pourrait
ne calculer que $j > i$ et recopier, ce qui divise le temps par deux — l'ordre de grandeur, lui, reste
$\Theta(N^{2})$. Ensuite le coût mémoire : le programme demande de « préciser autant que possible la taille
typique » des graphes manipulés, et ici les données du SDSS comptent des dizaines de milliers de
galaxies (figure 1 de l'énoncé), soit $10^{9}$ coefficients au bas mot. Une matrice d'adjacence complète
est donc, en vraie grandeur, le point de blocage de la méthode; le signaler en une phrase est un vrai
point de lucidité. Piège de programmation, enfin : `M = [[0] * n] * n` dupliquerait $n$ fois **la même**
ligne — le programme rappelle le caractère superficiel de la copie de listes.

**Question 27**

**Stratégie.** Le dictionnaire doit contenir toutes les galaxies, l'énoncé le dit, avec une distance
infinie sauf pour le départ. On remplit d'abord uniformément, on corrige ensuite la clef `depart` :
l'ordre évite le test dans la boucle.

**Rédaction.**
```
def initialisation_distance(G, depart):
# G : matrice d'adjacence ; depart : numero de la galaxie de depart.
# Renvoie {0: inf, 1: inf, ..., depart: 0}.
dist = {}
for i in range(len(G)):
dist[i] = float('inf')
dist[depart] = 0
return dist
```
Toutes les galaxies sont bien clefs de `dist` : au premier tour de la boucle `while` de la fonction
principale, aucune galaxie n'est encore dans l'arbre. La galaxie `depart` est à distance nulle de l'arbre :
c'est donc elle que choisira en premier la recherche du minimum (question 28), et l'arbre démarre
bien au bon endroit. $\square$

**Commentaire du correcteur.** Ne pas oublier `depart` dans le dictionnaire : si on l'en excluait,
la boucle principale ferait $N - 1$ tours et `mise_a_jour` ne serait jamais appelée depuis lui, donc le
premier sommet ajouté serait choisi au hasard parmi des distances infinies. La valeur $0$ pour `depart`
n'est pas cosmétique, c'est elle qui force le premier choix. Enfin `float('inf')` est le bon codage de «
pas encore atteignable » : la note de bas de page de l'énoncé rappelle qu'il est strictement supérieur
à toute valeur numérique ordinaire, ce qui rend le premier test de `mise_a_jour` toujours vrai.

**Question 28**

**Stratégie.** Il faut deux choses : trouver la clef de valeur minimale — sans `min`, proscrit par
l'annexe — et retirer cette clef du dictionnaire, puisque l'énoncé précise que la fonction modifie `dist`
et que la boucle `while len(dist) != 0` doit finir par s'arrêter.

**Rédaction.**
```
def recherche_distance_minimale(dist):
# dist : dictionnaire {galaxie: distance a l'arbre}, non vide.
# Retire du dictionnaire la galaxie de distance minimale et la renvoie.
x = None
for cle, valeur in dist.items():
if x is None or valeur < dist[x]:
x = cle # nouveau meilleur candidat
del dist[x] # la galaxie entre dans l'arbre
return x
```
La variable `x` contient à tout instant la clef de plus petite valeur parmi celles déjà examinées; le test
`x is None` traite le premier tour sans avoir à supposer quoi que ce soit sur les valeurs (elles peuvent
toutes valoir `float('inf')`). La suppression a lieu après le parcours, et non pendant : on ne modifie
pas un dictionnaire que l'on est en train de parcourir. Le coût est $\Theta(\vert$ `dist` $\vert)$. $\square$

**Commentaire du correcteur.** La suppression de la clef est le cœur de la question : sans
elle, `len(dist)` ne décroît jamais, la même galaxie est choisie indéfiniment et le programme ne
termine pas. C'est aussi elle qui rend `mise_a_jour` correcte, car cette fonction ne met à jour que
les `y` encore dans `dist`, c'est-à-dire hors de l'arbre. Deux remarques. L'instruction `del dist[x]` (ou
`dist.pop(x)`) ne figure pas dans la liste des constructions rappelées par l'annexe du sujet, qui n'y
mentionne pas la suppression d'une clef; elle est ici imposée par la spécification de l'énoncé, et il
est prudent de l'accompagner d'un commentaire, comme ci-dessus. Enfin, initialiser `x` à `None` plutôt
qu'à une valeur arbitraire évite le piège classique du minimum initialisé à un « grand nombre » : ici
toutes les distances peuvent valoir $+\infty$.

**Question 29**

**Stratégie.** Un variant de boucle est une quantité entière positive qui décroît strictement à chaque
tour : elle ne peut décroître qu'un nombre fini de fois. Le candidat naturel est le nombre de galaxies
restant à traiter.
**Rédaction.** Considérons la quantité

$V =$ `len(dist)`$,$ le nombre de clefs du dictionnaire `dist`
— $V$ est un entier naturel : c'est un cardinal, donc $V \geqslant 0$ à tout instant.
— $V$ décroît strictement à chaque tour de boucle. Un tour exécute deux instructions. L'appel
`recherche_distance_minimale(dist)` retire exactement une clef du dictionnaire (question 28) :
$V$ diminue de $1$. L'appel `mise_a_jour(dist, pred, x, G)` ne modifie que des valeurs déjà présentes — il n'écrit dist[y] que sous la garde if y in dist — : il n'ajoute aucune clef et n'en
retire aucune. Au total, $V$ perd exactement une unité par tour.
— Conclusion. La suite des valeurs prises par $V$ au fil des tours est une suite d'entiers naturels
strictement décroissante : elle est finie. La boucle `while len(dist) != 0` s'arrête donc, après
exactement $N =$ `len(G)` tours, puisque $V$ vaut $N$ à l'entrée (question 27) et décroît de $1$ par
tour jusqu'à $0$.
$\square$

**Commentaire du correcteur.** Le point qui fait la différence est la seconde puce : il ne suffit
pas de dire que `recherche_distance_minimale` retire une clef, il faut vérifier que `mise_a_jour` n'en

ajoute aucune — sinon $V$ ne décroîtrait pas. C'est précisément le rôle du test `if y in dist` dans le
code fourni, et c'est le genre de lecture attentive que la question réclame en demandant de « justifier
que ce soit un variant ». On prendra garde à ne pas confondre variant (terminaison) et invariant
(correction) : ici on ne démontre pas que l'arbre obtenu est de poids minimal, seulement que le calcul
s'arrête.

**Question 30**

**Stratégie.** On compte le coût de l'initialisation, puis celui d'un tour de boucle (deux appels),
puis on multiplie par le nombre de tours établi à la question 29. On s'appuie sur l'hypothèse de
l'annexe : le test d'appartenance d'une clef dans un dictionnaire est à coût constant dans le pire des
cas.
**Rédaction.** Soit $N =$ `len(G)` le nombre de galaxies.
1. `initialisation_distance(G, depart)` : une boucle de $N$ tours, chacun une insertion dans
un dictionnaire à coût constant, plus une affectation. Coût $\Theta(N)$.
2. `recherche_distance_minimale(dist)` : un parcours du dictionnaire, à coût constant par clef,
puis une suppression à coût constant. Coût $\Theta(\vert$ `dist` $\vert)$, majoré par $\Theta(N)$.

3. `mise_a_jour(dist, pred, x, G)` : une boucle de $N$ tours ( `range(len(G))`), chacun un test
d'appartenance en $O(1)$, un accès `G[x][y]` en $O(1)$ et au plus deux affectations. Coût $\Theta(N)$.
4. Boucle principale : elle effectue exactement $N$ tours (question 29), chacun composé d'un appel
de type 2 et d'un appel de type 3, donc de coût $\Theta(N)$ au plus. Le coût total est

$\Theta(N) + \sum_{t=1}^{N}\Theta(N) = \Theta(N) + \Theta(N^{2}),$

soit
$2$
$\frac{C(N) = \Theta(N ) dans le pire des cas}{l de recherche_distance_minimale pa}$

Plus finement, le $t$-ième appe rcourt $N - t + 1$ clefs, ce qui
donne $\sum_{t}(N -t+1) = N(N +1)/2 = \Theta(N^{2})$ : les deux fonctions contribuent chacune pour $\Theta(N^{2})$.

Remarque. Ce coût quadratique est incompressible ici, puisque le graphe est complet : il possède
$N(N - 1)/2$ arêtes, et sa seule construction (question 26) coûte déjà $\Theta(N^{2})$. $\square$

**Commentaire du correcteur.** L'énoncé impose la structure de la réponse (« on détaillera
brièvement chaque point du raisonnement, notamment les complexités pour chacune des fonctions
») : une réponse qui annonce $O(N^{2})$ sans le détail des trois fonctions ne répond pas à la question
posée. Deux justifications sont attendues au passage : le nombre de tours de la boucle principale
— c'est la question 29 qui le donne — et le coût constant du test `y in dist`, que l'annexe du
sujet accorde explicitement (« supposé de complexité constante dans le pire des cas »). Sans cette
hypothèse, le test serait linéaire et l'on obtiendrait $\Theta(N^{3})$.

**Question 31**

**Stratégie.** La contrainte $O(n)$ interdit de compter, pour chaque galaxie, le nombre de fois où
elle apparaît comme valeur (ce serait $O(n^{2})$). On fait l'inverse : un seul parcours du dictionnaire,
en incrémentant un compteur associé au prédécesseur rencontré. C'est exactement le comptage par
dictionnaire du programme de première année.

**Rédaction.**
```
def dico_galaxies_avec_successeurs(arbre):
# arbre : {galaxie: predecesseur}.
```

```
# Renvoie {galaxie ayant au moins un successeur: nombre de successeurs}.
nb_succ = {}
for y in arbre: # y parcourt les clefs de arbre
x = arbre[y] # x predecesseur de y : y successeur de x
if x in nb_succ:
nb_succ[x] = nb_succ[x] + 1
else:
nb_succ[x] = 1 # premier successeur rencontre pour x
return nb_succ
```
Correction. À la fin du parcours, une galaxie $x$ est clef de `nb_succ` si et seulement si elle a été
rencontrée au moins une fois comme valeur `arbre[y]`, c'est-à-dire si et seulement si elle a au moins
un successeur; et sa valeur est le nombre de $y$ tels que `arbre[y] == x`. Les galaxies sans successeur
ne sont jamais insérées, comme l'exige l'énoncé. La racine `depart`, qui n'est pas clef de `arbre`,
apparaît bien dans `nb_succ` dès qu'une galaxie la désigne comme prédécesseur.
Complexité. Un seul parcours de $n =$ `len(arbre)` clefs; le test d'appartenance, la lecture et
l'écriture dans un dictionnaire sont à coût constant. D'où

$\Theta(n)$ en temps, $O(n)$ en espace
$\square$

**Commentaire du correcteur.** L'énoncé demande explicitement $O(n)$ plutôt que $O(n^{2})$ : c'est
l'annonce que la solution en double boucle (pour chaque galaxie, compter combien de `y` la désignent)
est repérée et sanctionnée. Le réflexe à avoir est celui du comptage par dictionnaire : on ne cherche
pas les occurrences d'une valeur, on parcourt une fois et on incrémente. Deuxième point, signalé en
toutes lettres par l'énoncé : la racine n'est pas clef de `arbre` mais peut être clef de `nb_succ`; un code
qui initialiserait `nb_succ` avec les seules clefs de `arbre` l'oublierait, et l'élagage supprimerait alors la
racine.

**Question 32**

**Stratégie.** On lit la fonction : elle recalcule à chaque étape le dictionnaire des galaxies pourvues
d'un successeur, puis ne conserve dans l'arbre que les clefs qui y figurent. On dit ce que cela supprime,
puis on répète `nb_etapes` fois, et l'on interprète sur la figure 5.
**Rédaction.** Ce que fait la fonction. Une étape supprime de l'arbre toutes les galaxies qui n'ont
aucun successeur, c'est-à-dire celles qu'aucune autre galaxie ne désigne comme prédécesseur : ce
sont les feuilles de l'arbre orienté, les extrémités des branches. La fonction répète cette opération
`nb_etapes` fois. Comme la suppression des feuilles en crée de nouvelles — une galaxie dont tous les
successeurs viennent de disparaître devient à son tour une feuille — chaque étape raccourcit d'un cran
toutes les branches terminales. Après `nb_etapes` étapes, toute branche latérale de longueur inférieure
ou égale à `nb_etapes` a entièrement disparu, et seul subsiste le squelette de l'arbre. La racine, qui
n'est jamais clef de `arbre`, n'est pas concernée; et la fonction ne modifie pas le dictionnaire reçu,
puisqu'elle reconstruit un dictionnaire neuf à chaque étape et se contente de réaffecter la variable
locale `arbre`.
Intérêt astronomique. L'arbre couvrant relie toutes les galaxies, y compris celles qui, au sein
d'un amas dense, ne font que se rattacher à leur plus proche voisine : il en résulte les « radicules »
visibles sur la figure 5(a), un fouillis de petites branches le long du filament et à l'intérieur des amas.
L'élagage les fait disparaître (figure 5(b)) et ne laisse que les chemins longs, c'est-à-dire

le tracé du filament galactique principal, débarrassé de ses ramifications

ce qui est précisément la structure que l'astronome cherche à mettre en évidence. Le paramètre
`nb_etapes` règle la sévérité de la taille : trop faible, le fouillis reste; trop élevé, on ronge le filament
lui-même par ses deux extrémités. $\square$

**Commentaire du correcteur.** Deux confusions à éviter. Un « sommet sans successeur » n'est
pas un sommet sans prédécesseur : dans ce dictionnaire, chaque clef possède exactement un prédécesseur (sa valeur), et ce sont les valeurs qui font les successeurs. Ensuite, l'élagage ne supprime
pas seulement les feuilles initiales : la répétition est le mécanisme essentiel, c'est elle qui raccourcit
progressivement les branches, et une description qui l'omet manque l'effet observé sur la figure 5.
On peut ajouter que la fonction laisse dans les valeurs des galaxies qui ne sont plus clefs — l'arbre
élagué reste une description d'arêtes cohérente, mais ce n'est plus un arbre couvrant de toutes les
galaxies.

$r r r$

$a b a b b$

$c d e e$

$g$

(a) arbre initial (b) après une étape (c) après deux étapes

**Figure 7** – Effet de `elagage`. Les flèches vont de chaque galaxie vers son prédécesseur; les sommets
grisés sont ceux qui n'ont aucun successeur, donc ceux que l'étape suivante supprimera. La branche
ldaitcétrioanlena $r$ ir $\leftarrow$ e, n $b$'es $\leftarrow$ t ja $e$ m $\leftarrow$ ais $g$ supseprriamcéceo.urcit d'un cran par étape; la racine $r$, qui n'est pas clef du

**Question 33**

**Stratégie.** Deux parcours de l'arbre : le premier calcule la longueur moyenne $\ell_{m}$ des liaisons
— chaque clef `y` décrit une liaison, de poids `G[y][arbre[y]]` — le second reconstruit un dictionnaire neuf en écartant les liaisons trop longues. Reconstruire plutôt que supprimer garantit que les
arguments ne sont pas modifiés, comme l'exige l'énoncé.

**Rédaction.**
```
def separation(G, arbre, alpha):
# G : matrice d'adjacence ; arbre : {galaxie: predecesseur} ;
# alpha : coefficient empirique. Ne modifie ni G ni arbre.
n = len(arbre)
if n == 0:
return {} # aucune liaison : rien a separer
total = 0
for y in arbre: # 1er parcours : longueur moyenne
total = total + G[y][arbre[y]]
lm = total / n
resultat = {}
for y in arbre: # 2e parcours : filtrage des liaisons
if G[y][arbre[y]] <= alpha * lm:
resultat[y] = arbre[y]
return resultat
```
Le dictionnaire renvoyé décrit le même arbre privé des liaisons de longueur supérieure à $\alpha\ell_{m}$ : les
sommets ainsi détachés ne sont plus reliés au reste, et le graphe se scinde en plusieurs composantes
connexes — sur la figure 3, l'amas isolé se sépare du filament. Le coût est $\Theta(n)$ avec $n =$ `len(arbre)`.
Deux précisions de rédaction. Le calcul se fait avec les coefficients de `G`, c'est-à-dire avec les
carrés des distances (question 25) : la « longueur moyenne des liaisons » est donc ici une moyenne

de carrés. Si l'on veut raisonner sur les longueurs elles-mêmes, il faut remplacer `G[y][arbre[y]]`
par `G[y][arbre[y]] ** 0.5` aux deux endroits — dans la moyenne et dans le test — sous peine de
comparer des grandeurs hétérogènes; le paramètre $\alpha$, choisi empiriquement par l'astronome, absorbe
la convention retenue. Par ailleurs, l'énoncé décrit le seuil comme strict (« supérieure à $\alpha\ell_{m}$ ») : on
conserve donc les liaisons vérifiant $\leqslant \alpha\ell_{m}$. $\square$

**Commentaire du correcteur.** Trois exigences dans une seule question. La consigne « les
arguments ne doivent pas être modifiés » est explicite : il ne faut ni supprimer de clefs dans `arbre`,
ni renvoyer `arbre` lui-même — on construit un dictionnaire neuf. Ensuite, la moyenne se calcule
sur toutes les liaisons de l'arbre reçu, donc en un premier parcours complet, avant tout filtrage :
la calculer au fil du second parcours donnerait un seuil qui dépend de l'ordre des clefs. Enfin le
cas dégénéré `len(arbre) == 0` provoque une division par zéro; il ne se présente pas dans l'usage
prévu, mais le traiter en deux lignes est exactement la précaution que le programme attend d'une
spécification propre.

**FIN**
