# Mines-Ponts 2026 — Informatique 2 — filière MPI

Copie rédigée et commentée

Session 2026 — durée 4 heures — 38 questions
## En-tête

**Épreuve.** Concours commun Mines-Ponts, session 2026, deuxième épreuve d'informatique, filière
MPI. Sujet intitulé Regards contemporains sur des algorithmes des années 1990 — conception et
optimisation pour moteurs de jeux vidéo. Quatre heures, 38 questions, langage C imposé pour la
programmation et SQL pour les requêtes.
**Thème et fil directeur.** Le sujet suit une seule et même donnée — le monde d'un jeu vidéo
rétro, c'est-à-dire un ensemble de salles reliées par des passages orientés et pondérés — à travers
quatre représentations successives, et interroge à chaque étape l'adéquation entre la structure de
données et la contrainte matérielle. On part du stockage relationnel (partie 1 : le monde est une base
de données, on l'interroge en SQL), on passe à la représentation chaînée en mémoire (partie 2.1 :
listes de passages sortants, coûteuse en pointeurs), puis à la représentation contiguë CSR (partie 2.2 :
trois tableaux, un accès en temps constant au degré, une empreinte mémoire réduite d'environ 40%).
La partie 2.3 et la partie 3 exploitent cette représentation pour la recherche de chemins : parcours
en largeur, Dijkstra initialisé par ce parcours, puis $A^{\ast}$ et sa variante pondérée, dont on démontre
qu'elle rend un chemin $w$-optimal. La partie 4 change d'objet et de structure : l'arbre BSP, parcouru
en infixe puis dérécursivé par déroulage explicite, sert enfin à engendrer procéduralement la carte
du jeu. Le fil rouge est donc toujours le même : quelle information paie-t-on, et en quelle monnaie
— octets, pointeurs, expansions de sommets, optimalité du chemin?
**Avertissement sur les commentaires.** Les blocs « Commentaire du correcteur » n'engagent
que la lecture du rédacteur : ils signalent le piège que j'identifie dans la question, l'erreur que je juge
la plus probable, et le point de vigilance à tenir. Aucune statistique, aucun taux de réussite et aucun
barème officiel n'y figure : à la date de rédaction, aucune source d'autorité n'est publiée sur cette
session, et avancer de tels chiffres reviendrait à les inventer. Les seules attentes citées ici sont celles
que l'énoncé formule lui-même dans ses préliminaires (correction, lisibilité, structuration, gestion de
la mémoire, initialisation des structures, usage d' `assert`, concision).
## Carte stratégique

**Structure et indépendance des parties.** Le sujet annonce des parties « largement indépendantes ». C'est exact, à trois réserves près, qui commandent l'ordre de traitement :
— la partie 2.2 (CSR) réutilise les structures de la partie 2.1, mais uniquement dans la question 17
(conversion);

— les parties 2.3 et 3 travaillent toutes sur la structure CSR : il faut avoir compris la convention
`indices[s]..indices[s+1]-1` avant d'écrire une ligne de parcours;

— la partie 4 est totalement autonome et ne coûte que la lecture de deux pages : c'est la partie à
ne pas laisser tomber faute de temps.

**Ordre de traitement conseillé.** En quatre heures, sur 38 questions, le budget moyen est de six
minutes par question. Il est donc décisif de ne pas s'attarder sur les questions de rédaction pure. Je
conseille :
**1. Q1–Q5** (SQL, $\sim$ 25 min). Cinq requêtes courtes, sans piège autre que le choix jointure interne
/ jointure externe et `GROUP BY` / `HAVING`. Rentabilité maximale.

**2. Q6–Q11** ( $\sim$ 30 min). Programmation C élémentaire sur listes chaînées, puis deux questions de
comptage mémoire. Q10 et Q11 sont des questions de cours déguisées : elles se traitent en cinq
lignes chacune.

**3. Q12–Q19** ( $\sim$ 45 min). Cœur technique « facile » du sujet. Q14 et Q15 se répondent en une ligne
si l'on a compris la sentinelle; Q17 est la première vraie question de programmation.

**4. Q34–Q38** ( $\sim$ 45 min). Traiter la partie 4 avant la partie 3 : Q34 et Q36 sont quasi immédiates,
Q35 est une question à deux lignes de réponse, et Q37 est offerte. Seule Q38 demande de la
réflexion.

**5. Q20–Q23** ( $\sim$ 40 min). Parcours en largeur puis Dijkstra. Q23 est la question de programmation
la plus longue du sujet.

**6. Q24–Q33** ( $\sim$ 55 min). Bloc de rédaction. Q25, Q28–Q32 sont des questions de discussion qui se
traitent en quelques phrases chacune; Q24, Q26, Q27 et Q33 sont des démonstrations.

**Questions que je juge discriminantes.** Par ordre de difficulté croissante telle que je l'estime :
— **Q3** — la seule requête où une jointure externe est nécessaire (« pour chaque salle », y compris
celles sans passage sortant);

— p **Q** a **1** s **7** ou—blilearclaonsveenrtsiinoenlleli;stes $\rightarrow$ CSR : il faut remplir `indices` avant de parcourir la liste, et ne

— **Q23** — l'initialisation par le parcours en largeur change subtilement l'algorithme de Dijkstra : la
transposition naïve est fausse (voir le commentaire de la question);

— **Q24** et **Q33** — les deux démonstrations d'optimalité. Elles reposent sur le même lemme, qu'il
faut isoler;

— **Q27** — la question la plus conceptuelle du sujet : pourquoi la monotonie dispense de rouvrir les
sommets;

— **Q38** — il faut voir que le nœud $i$ découpe la région $i$ en les régions $2i + 1$ et $2i + 2$; sans cette
identification, la question est inextricable.

**Conseils de forme propres à cette épreuve.** Le sujet impose explicitement ses critères : concision, structuration, gestion de la mémoire, initialisation des structures, usage d' assert. Il précise
que « les fragments de code demandés sont courts et excèdent rarement une dizaine de lignes » :
une fonction de trente lignes est un signal d'erreur de conception. Les sept en-têtes standards sont
supposés inclus; en revanche `<math.h>` n'en fait pas partie — toute racine, tout logarithme doit être
calculé à la main (voir Q38).
## Partie 1 — Représentation relationnelle des données

**Question 1**

**Stratégie.** La question porte sur la traduction d'une association du modèle entité–association en
schéma relationnel. Il faut d'abord lire la cardinalité dans l'énoncé (« chaque salle pouvant contenir
aucun, un ou plusieurs objets », et implicitement un objet est posé dans une salle et une seule), puis

rappeler la règle de traduction : une clé étrangère est un attribut atomique, elle ne peut donc porter
qu'une seule référence et doit être placée du côté où la cardinalité vaut 1.

**Rédaction.** L'association « être placé dans » relie les entités `objet` et `salle` avec les cardinalités
suivantes :
— un objet est placé dans exactement une salle;

— une salle contient zéro, un ou plusieurs objets.
I $($ l $0,$ s $N$'ag$)$ idtudocôntcéd `s`' `a` u `l` n `l` e `e`.association **un-à-plusieurs** ( $1 \rightarrow N$), de cardinalité $(1,1)$ du côté `objet` et

àca-dsiLriceaid:raècgnhlsaeqldaueetatlrbigalendeudcodtneiot `o` nc `b` hd `j` a' `e` uq `t` nueenealisgdsnéoesciignaneteioréqnfué $1$'rue $\rightarrow$ nnece $N$ saqlueles',utnddeoenspceluall'ceaetlrtirglinabeuctldée `s` é `a` lt' `l` ra `l` au `e` nt `_` gre `i` èr `d` teaybdluees.tcôCat'téeos $N$ mt ib,qicue'neeseltet-

bien défini.
L'attribut symétrique `objet_id` dans `salle` serait au contraire mal formé :
— une salle contenant $k \geq 2$ objets exigerait $k$ valeurs dans un unique attribut, ce qui viole l'atomicité des attributs du modèle relationnel;

— la seule échappatoire serait de dupliquer la ligne de la salle une fois par objet, ce qui détruirait
l'unicité de la clé primaire `salle.id` et dupliquerait inutilement `nom`, `x` et `y` (redondance, donc
risque d'incohérence lors d'une mise à jour);

— enfin une salle vide devrait porter une valeur nulle, alors qu'avec le schéma retenu elle est simplement absente de la table objet.
dEun crôéstuém«ép:lul'saiesusorscia»,tiiocni d `o` a `b` n `j` s `eto`– `bsjaeltl`. `e` est de cardinalité $1 \rightarrow N$, et la clé étrangère se place toujour $\square$ s

association $1 \rightarrow N$ : clé étrangère du côté « plusieurs »

$i_{d,} s_{alle_id,} t_{ype} \frac{salle_id}{(1,1) (0,N} i_{d,} n_{om,} x_{,}$ y
**objet salle**
$)$

entree $(1,1)$ des deux côtés sortie

**passage**
id, entree, sortie, cout

**Figure 1** – Schéma relationnel du monde. La clé étrangère `salle_id` est portée par `objet` parce que
c'est le côté de cardinalité 1; la table `passage`, qui porte deux clés étrangères vers `salle`, réifie une
association $N \rightarrow N$ orientée et pondérée — c'est exactement un arc du graphe étudié en partie 2.

**Commentaire du correcteur.** Ce commentaire n'engage que ma lecture de l'énoncé. Le piège de
la question est sa fausse évidence : beaucoup répondront « parce qu'une salle peut contenir plusieurs
objets » et s'arrêteront là. C'est la bonne intuition, mais ce n'est pas encore un argument : il faut dire
pourquoi cela interdit `objet_id` dans `salle`, à savoir l'atomicité des attributs, et donc la duplication
de lignes ou la perte de la clé primaire. Second point de vigilance : la question demande explicitement
« la cardinalité de l'association ». Ne pas la donner, ou la donner sans préciser de quel côté vaut
lqeuvoeir, tcoouûttee àamcobuigpuïstûér. dEensfipno,inretsm. aJr'qécureirs lqeused `p` eu `a` x `ss` n `a` o `g` t `e` ateisotnsl,a $1$ ré $\rightarrow$ ific $N$ atieotnledc'uonueplaes $($ s $1$ o$,$ c $1$ ia$)$ t$/$ i $($ o $0$ n$,NN)$, $\rightarrow$ pou $N$ r

n'est pas demandé, mais c'est une phrase gratuite qui montre que le modèle est compris.

**Question 2**

**Stratégie.** « Accessible directement depuis » signifie : il existe un passage dont l'entrée est la
salle `'ENTRÉE'` et dont la sortie est la salle cherchée. Comme la table `passage` ne stocke que des
identifiants, il faut joindre deux fois la table `salle` : une fois pour reconnaître la salle de départ
par son nom, une fois pour récupérer le nom de la salle d'arrivée. D'où l'usage obligatoire d'alias de
tables.

**Rédaction.**

`SELECT DISTINCT arr.nom`
`FROM passage AS p`
```
JOIN salle AS dep ON p.entree = dep.id
JOIN salle AS arr ON p.sortie = arr.id
WHERE dep.nom = 'ENTRÉE';
```
La jointure interne suffit : on ne veut que les salles effectivement atteintes par un passage. Le
`DISTINCT` élimine les doublons dans le cas — non exclu par l'énoncé — où deux passages distincts
relieraient la même paire de salles. $\square$

**Remarque.** Si l'on préfère éviter la double jointure, la sous-requête suivante est également correcte :

`SELECT nom FROM salle`
```
WHERE id IN (SELECT p.sortie FROM passage AS p
JOIN salle AS dep ON p.entree = dep.id
WHERE dep.nom = 'ENTRÉE');
```
L'opérateur `IN` dédoublonne par construction, le `DISTINCT` y est inutile. Les requêtes imbriquées
sont explicitement au programme de MPI.

**Commentaire du correcteur.** Le piège est l'auto-jointure : la table `salle` doit apparaître deux
fois avec deux alias distincts, sans quoi `nom` est ambigu et la requête n'a plus de sens. L'erreur que
j'attends le plus souvent est d'écrire `WHERE salle.nom = 'ENTRÉE'` tout en projetant `salle.nom` —
ce qui renverrait `'ENTRÉE'` autant de fois qu'il y a de passages sortants. Point de vigilance secondaire :
la salle `'ENTRÉE'` peut boucler sur elle-même; l'énoncé ne l'interdit pas, et la requête ci-dessus la
renverra alors, ce qui est le comportement attendu. Enfin, le `DISTINCT` n'est sans doute pas exigé,
mais le justifier en une phrase est un signe de rigueur peu coûteux.

**Question 3**

**Stratégie.** La formule « pour chaque salle » est décisive : il faut faire apparaître toutes les salles,
y compris celles qui n'ont aucun passage sortant et qui doivent recevoir le compte $0$. Une jointure
interne les éliminerait. On utilise donc une jointure externe gauche depuis `salle`, un regroupement
par salle, et — point technique — on compte un attribut de la table jointe, jamais `*`.

**Rédaction.**
```
SELECT s.nom, COUNT(p.id) AS nb_passages_sortants
FROM salle AS s
LEFT JOIN passage AS p ON p.entree = s.id
GROUP BY s.id, s.nom;
```
Deux points méritent d'être justifiés.

— Pourquoi **LEFT JOIN** ? Pour une salle sans passage sortant, la jointure externe gauche produit
tout de même une ligne, dont les attributs issus de `passage` valent `NULL`.

— Pourquoi **COUNT(p.id)** et non **COUNT(\*)** ? Parce que `COUNT(*)` compte les lignes du groupe, y
compris la ligne artificielle créée par la jointure externe : une salle sans passage recevrait $1$ au lieu
de $0$. En revanche `COUNT` appliqué à une colonne ignore les valeurs `NULL`, et renvoie donc bien $0$.
Le regroupement porte sur `s.id` (la clé primaire) et non sur `s.nom` seul : rien dans l'énoncé n'impose
l'unicité des noms de salles, et deux salles homonymes doivent être comptées séparément. $\square$

**Commentaire du correcteur.** C'est, à mon sens, la question la plus discriminante de la partie 1,
et pourtant la plus courte. Deux erreurs se cumulent facilement et sont indépendantes l'une de
l'autre : la jointure interne (qui fait disparaître les salles sans issue) et le `COUNT(*)` (qui leur donne
1 au lieu de 0). Une copie qui écrit `LEFT JOIN` mais `COUNT(*)` n'a rien gagné. Point de vigilance : le
regroupement sur la clé primaire plutôt que sur le nom; ce n'est probablement pas sanctionné, mais
c'est le réflexe correct, et il coûte cinq caractères.

**Question 4**

**Stratégie.** Ici la restriction « possédant au moins un passage sortant » rend la jointure interne
légitime : c'est exactement l'ensemble des salles qui survivent à la jointure. On regroupe par salle,
on agrège par `MIN`, et on trie selon le double critère demandé, en prenant garde à l'ordre des clauses
`ORDER BY`.

**Rédaction.**
```
SELECT s.nom, MIN(p.cout) AS cout_min
FROM salle AS s
JOIN passage AS p ON p.entree = s.id
GROUP BY s.id, s.nom
ORDER BY cout_min DESC, s.nom ASC;
```
Justifications, dans l'ordre du texte de la question :
— « pour chaque salle possédant au moins un passage sortant » : la jointure interne supprime précisément les salles de degré sortant nul, il est donc inutile d'ajouter une clause
`HAVING COUNT(p.id) >= 1` ;

— « le coût minimal d'un passage sortant » : agrégat `MIN(p.cout)` sur le groupe;

— « en triant par ordre décroissant du coût minimal » : première clé de tri, `DESC`;

— « et en cas d'égalité, par ordre alphabétique sur le nom » : seconde clé, `ASC` (l'ordre lexicographique
usuel, conformément au programme). $\square$

**Commentaire du correcteur.** Trois pièges, tous de lecture. Premièrement, on pourrait croire
qu'il faut ici encore une jointure externe, par symétrie avec la question 3 : non, la restriction de
l'énoncé rend la jointure interne exactement adéquate — et une `LEFT JOIN` ferait apparaître des
salles de coût minimal `NULL`, donc une réponse fausse. Deuxièmement, l'ordre des deux clés de tri
est imposé par l'énoncé et n'est pas interchangeable. Troisièmement, trier sur `MIN(p.cout)` plutôt
que sur l'alias `cout_min` est également accepté par la norme SQL; les deux écritures se valent, mais
mélanger un alias dans le `WHERE` (au lieu du `ORDER BY`) serait une faute. Point de vigilance : ne pas
écrire `WHERE MIN(p.cout) ...` — un agrégat ne peut pas figurer dans une clause `WHERE`, c'est le
rôle de `HAVING`.

**Question 5**

**Stratégie.** Même schéma qu'à la question 3, mais avec un filtre portant sur l'agrégat. Le programme distingue explicitement WHERE (filtrage des lignes avant regroupement) de HAVING (filtrage
des groupes après agrégation) : c'est ce second qu'il faut ici. On remarque de plus que la contrainte
« au moins deux objets » élimine d'office les salles vides, ce qui dispense de la jointure externe.

**Rédaction.**
```
SELECT s.nom, COUNT(o.id) AS nb_objets
FROM salle AS s
JOIN objet AS o ON o.salle_id = s.id
GROUP BY s.id, s.nom
HAVING COUNT(o.id) >= 2;
```
La jointure interne suffit : une salle sans objet aurait un compte nul, donc serait de toute façon
écartée par le `HAVING`. Le filtre porte sur un agrégat, il ne peut donc pas être placé dans une clause
`WHERE`. $\square$

**Remarque.** Écrire `HAVING nb_objets >= 2` en réutilisant l'alias fonctionne sur la plupart des moteurs, mais n'est pas garanti par la norme SQL : l'alias de la clause SELECT n'est en principe défini
qu'après l'évaluation du `HAVING`. Répéter l'agrégat est le choix sûr.

**Commentaire du correcteur.** Le piège annoncé de la question est le couple `WHERE`/ `HAVING`;
l'erreur que j'attends est `WHERE COUNT(o.id) >= 2`, qui est syntaxiquement invalide. Point de vigilance moins visible : la formule « pour chaque salle » de l'énoncé pourrait faire craindre, comme
en question 3, l'obligation d'une jointure externe. Ici la fin de la phrase (« en ne conservant que les
salles contenant au moins deux objets ») annule cette obligation. C'est un bon réflexe, en SQL, de
se demander systématiquement quelles lignes le filtre final laisse survivre avant de choisir le type de
jointure : cela évite d'écrire des requêtes inutilement lourdes.
## Partie 2 — Représentation en mémoire et navigation dans le monde

**Question 6**

**Stratégie.** Trois niveaux d'allocation sont à enchaîner : la structure `monde` elle-même, le tableau
de `n` pointeurs `salle*`, puis les `n` structures `salle`. Le sujet insiste sur « la bonne initialisation des
structures » : il faut donc renseigner `taille`, poser `id` égal à l'indice (l'énoncé garantit cette coïncidence) et surtout initialiser passages à NULL, faute de quoi tout parcours ultérieur déréférencerait
un pointeur non initialisé.

**Rédaction.**

`monde* monde_init(int n) {`
`assert(n >= 0);`
```
monde* m = malloc(sizeof(monde));
assert(m != NULL);
m->taille = n;
m->salles = malloc(n * sizeof(salle*));
assert(n == 0 || m->salles != NULL);
for (int i = 0; i < n; i++) {
```

```
m->salles[i] = malloc(sizeof(salle));
assert(m->salles[i] != NULL);
m->salles[i]->id = i;
m->salles[i]->passages = NULL; /* liste de passages vide */
}
return m;
}
```
La fonction effectue $1 + 1 + n$ allocations et s'exécute en $O(n)$. $\square$

**Remarque.** La disjonction `n == 0 || m->salles != NULL` n'est pas une coquetterie : la norme C
autorise `malloc(0)` à renvoyer `NULL` sans qu'il s'agisse d'un échec. Un `assert(m->salles != NULL)`
nu serait donc un test faux pour $n = 0$. Le même raisonnement s'appliquera à la question 13.

tableau **salles** (4 pointeurs)
**monde**
salles $\bullet$
taille $= 4$ 0 1 2 3

id=0 id=1 id=2 id=3
$\bullet \bullet \bullet \bullet$

c=2, s=1 c=1, s=2 c=4, s=0 c=6, s=1
**NULL NULL**
c=5, s=3 c=3, s=4
**NULL NULL**

**Figure 2** – Représentation chaînée d'un monde à 4 salles (les données sont celles des salles 0 à 3
de l'exemple de la question 12). Chaque case grise porte un couple ( `cout`, `sortie`) et un pointeur
`suivant`. On dénombre $1 + 1 + n_{s} + n_{p}$ blocs alloués : c'est le prix caché de cette représentation.

**Commentaire du correcteur.** La faute que j'attends le plus est l'oubli, dans chaque salle, du
champ `passages` mis à `NULL` : le code « fonctionne » alors sur un monde jamais peuplé, mais tout
parcours part dans la nature. Vient ensuite l'allocation manquante des salles elles-mêmes : allouer
le tableau de pointeurs ne crée aucune salle. Point de vigilance : `malloc(n * sizeof(salle*))` et
non `malloc(n * sizeof(salle))` — le tableau contient des pointeurs vers des salles. Enfin, le sujet
recommande explicitement `assert`; les tests d'allocation sont donc valorisés, mais ils ne doivent pas
noyer le code, qui doit rester d'une quinzaine de lignes.

**Question 7**

**Stratégie.** Le degré sortant est la longueur de la liste chaînée `m->salles[s]->passages`. On la
parcourt du premier maillon jusqu'au pointeur `NULL` en incrémentant un compteur.

**Rédaction.**
```
int monde_degre(monde* m, int s) {
assert(m != NULL && 0 <= s && s < m->taille);
int d = 0;
for (passage* p = m->salles[s]->passages; p != NULL; p = p->suivant) {
d++;
}
```

`return d;`
`}`

La boucle s'arrête car la liste est finie et se termine par `NULL`; la complexité est $O(d)$ où $d$ est le
degré cherché. $\square$

**Commentaire du correcteur.** Question de prise en main. Deux erreurs classiques sur les listes
chaînées : le test d'arrêt `p->suivant != NULL` (qui oublie le dernier maillon) et l'avancement
`p = p->suivant` oublié dans le corps de la boucle, qui boucle indéfiniment — d'où l'intérêt de
la forme `for`, qui rend l'avancement structurellement impossible à oublier. Point de vigilance : la
vérification $0 \leq s < m$`->taille` n'est pas décorative, c'est exactement le genre de garde que le sujet
appelle en recommandant `assert`. À noter enfin, pour la question 14 : ce degré coûte ici $O(d)$, alors
qu'il coûtera $O(1)$ en CSR.

**Question 8**

**Stratégie.** L'énoncé impose de réutiliser `monde_degre`. Le nombre total de passages sortants du
monde est la somme des degrés sortants de toutes les salles.

**Rédaction.**
```
int monde_sommeDegres(monde* m) {
assert(m != NULL);
int total = 0;
for (int s = 0; s < m->taille; s++) {
total += monde_degre(m, s);
}
return total;
}
```
Chaque passage étant sortant d'exactement une salle, cette somme vaut bien le nombre total $n_{p}$ de
passages du monde. La complexité est $O(n_{s} + n_{p})$ : chaque appel à `monde_degre` parcourt une liste,
et les listes forment une partition des passages. $\square$

**Commentaire du correcteur.** Question offerte, à condition de respecter la consigne : elle dit «
en utilisant la fonction `monde_degre` ». Réécrire un double parcours de listes chaînées répond à côté
de la question posée et fait perdre du temps. Point de vigilance : la justification « chaque passage
est sortant d'exactement une salle » tient en une ligne et vaut mieux que rien; c'est elle qui identifie
la somme des degrés au nombre de passages, résultat réutilisé aux questions 15 et 17.

**Question 9**

**Stratégie.** Même double boucle que pour la somme des degrés, mais on accumule `p->cout` au lieu
de $1$. On ne peut pas cette fois passer par `monde_degre`, qui ne rend pas les coûts : on parcourt donc
explicitement les listes.

**Rédaction.**
```
int monde_coutTotal(monde* m) {
assert(m != NULL);
int total = 0;
```

```
for (int s = 0; s < m->taille; s++) {
for (passage* p = m->salles[s]->passages; p != NULL; p = p->suivant) {
total += p->cout;
}
}
return total;
}
```
Complexité $O(n_{s} + n_{p})$, mémoire auxiliaire $O(1)$. $\square$

**Remarque.** Les coûts étant des entiers strictement positifs, la somme peut dépasser la capacité
d'un `int` 32 bits si le monde est très grand. Dans le contexte du sujet (au plus quelques milliers de
passages, coûts modestes), le débordement est exclu; en toute rigueur on choisirait un `int64_t` de
`<stdint.h>`, que l'énoncé autorise à supposer inclus.

**Commentaire du correcteur.** Rien de piégeux, sinon la tentation de factoriser à tout prix avec
la question précédente. Le point de vigilance que je retiens est le débordement : le mentionner en
une phrase est exactement le type de remarque que le sujet appelle en demandant « une gestion
rigoureuse des erreurs », sans qu'il faille pour autant alourdir le code.

**Question 10**

**Stratégie.** Il s'agit d'un dénombrement, structure par structure. Avec des entiers et des pointeurs
tous sur 32 bits, soit 4 octets, tous les champs ont la même taille et le même alignement : aucun
octet de remplissage n'est inséré par le compilateur, et la taille d'une structure est la somme des
tailles de ses champs. On énumère ensuite le nombre d'exemplaires de chaque structure.

**Rédaction.** Posons $o = 4$ octets (32 bits). Les tailles unitaires sont :

`sizeof(monde)` $= 4 + 4 = 8$ octets$,$
`s` $\{_{a}\}_{ll}\{_{e}\}_{s}$ `t` $\{_{a}\}_{il}\{_{l}\}_{e}$
`sizeof(salle)` $= 4 + 4 = 8$ octets$,$
$\{\}_{id}\{\} p_{a}\{_{s}\}_{sa}\{_{g}\}_{es}$

`sizeof(passage)` $= 4 + 4 + 4 = 12$ octets$.$
$\{_{c}\}_{ou}\{_{t}\}$ `s` $\{_{o}\}_{rt}\{_{i}\}_{e} s_{u}\{_{i}\}_{v}\{_{a}\}_{nt}$

Le monde comporte : une structure `monde`, un tableau de $n_{s}$ pointeurs `salle*`, $n_{s}$ structures `salle`
et $n_{p}$ structures `passage` (une par passage, chaque passage n'étant stocké que dans la liste de sa
salle d'entrée). D'où

$M_{listes}(n_{s},n_{p}) = 8 + 4n_{s} + 8n_{s} + 12n_{p} = 12n_{s} + 12n_{p} + 8$ octets$.$

$\square$

**Remarque.** Ce décompte ignore le surcoût de l'allocateur : en pratique `malloc` range devant chaque
bloc un en-tête de quelques octets et arrondit la taille. Avec $1+1+n_{s} +n_{p}$ blocs alloués, ce surcoût
est du même ordre que la donnée elle-même. Le résultat ci-dessus est donc une **minoration** de
l'occupation réelle — ce qui renforcera la conclusion de la question 11.

**Commentaire du correcteur.** Trois oublis me paraissent probables : le tableau de pointeurs
`salles` (qui coûte $4n_{s}$ octets et que l'on confond volontiers avec les salles elles-mêmes), la structure
`monde` (8 octets, négligeables mais demandés), et le pointeur `suivant` dans `passage` (qui fait passer
le passage de 8 à 12 octets, soit 50% de surcoût, et c'est tout le sujet de la partie 2.2). Point de

vigilance : justifier l'absence de remplissage. Ce n'est pas une évidence en C — avec un pointeur
64 bits et un `int` 32 bits, `sizeof(salle)` vaudrait 16 et non 12 — et c'est précisément pourquoi
l'énoncé prend soin de fixer les deux à 32 bits.

**Question 11**

**Stratégie.** L'énoncé demande un ordre de grandeur « sans calcul détaillé » : on injecte $n_{p} = 4n_{s}$
dans la formule de la question 10, on néglige le terme constant, et on compare à la capacité disponible.

**Rédaction.** Avec $n_{p} = 4n_{s}$ :

$M_{listes} = 12n_{s} + 12 \times 4n_{s} + 8 \simeq 60n_{s}$ octets$.$

La mémoire disponible est $64$ Ko $= 64 \times 1024 = 65536$ octets. La condition $60n_{s} \leq 65536$ donne

$n_{s} \leq \frac{65536}{60} \simeq 1092.$

L'ordre de grandeur cherché est donc **1 000 salles**. $\square$

Cette valeur est d'ailleurs une borne optimiste : comme noté à la question 10, les $1+1+n_{s}+n_{p} \simeq$
$5n_{s}$ blocs alloués s'accompagnent chacun d'un en-tête d'allocateur, ce qui ne peut que rapprocher
la capacité réelle de $1000$ par le bas, jamais de $10000$.

**Commentaire du correcteur.** Le vrai piège est arithmétique : oublier le facteur 4 du nombre
de passages fait tomber sur $65536/12 \simeq 5500$, et l'on hésite alors entre $1000$ et $10000$. La question
distingue donc ceux qui ont compris que ce sont les passages, quatre fois plus nombreux et 50%
plus lourds, qui dominent l'empreinte. Point de vigilance : l'énoncé demande explicitement de ne pas
faire de calcul détaillé; une demi-page de calculs exacts sur les octets d'alignement serait du temps
perdu. Deux lignes et le choix de la valeur suffisent. À noter : $64$ Ko vaut $65536$ octets et non $64000$,
mais le choix n'a évidemment aucune incidence sur l'ordre de grandeur.

**Question 12**

**Stratégie.** Le tableau `indices` a $n_{s}+1$ cases, donc $n_{s} = 6-1 = 5$ salles, numérotées de 0 à 4; la senteitn c el o l u e tisn. d O ic n e d s é [ c 5 o] up = e 7 alcoornsfilersmdee $nu^{p}$ x $=$ ta $7$ blpeaaussxagseelso,nceleqsutiraenstchbeiesn $\left[$ i la nd lo i n ce gu s[ eu s r]$,$ c i o n m d m ic u e n s e [s d + e 1s]o$-$ rt $1$ i $\right]$ e. s

**Rédaction.** Le découpage des tranches donne :

salle $s$ tranche $k$ arcs $s \rightarrow$ **sorties[k]** coûts

01 $\left[02,,12\right] 01 \rightarrow\rightarrow 12$, $0 \rightarrow 3$ 21, 5

23 $\left[35,,45\right] 23 \rightarrow\rightarrow 01$, $2 \rightarrow 4$ 46, 3

4 $\left[6,6\right] 4 \rightarrow 2$ 2

Le graphe orienté pondéré associé comporte 5 sommets et 7 arcs, représentés ci-dessous. $\square$

1

2 1
6
4
0 2

5 3 2

3 4

**Figure 3** – Graphe orienté pondéré codé par la représentation CSR de la question 12. Les arcs
lg $2$ ers $\rightarrow$ apcoh $4$ nefeoetsn $4$ tdfr $\rightarrow$ oeret $2$ enmsuoennnettadcreoêuntxne.epxLaees.ssaogmesmdeitst3innc'tas,qdue'ucnoûptasss3ageet s2o:rtlaengtrmapahise eesstt aotrtieeingtnéa,bolne ndeeppueiust0p;ales

0 1 2 3 4 5 6
`sorties` 1 3 2 0 4 1 2

`couts` 2 5 1 4 3 6 2

salle 0 1 salle 2 3 4

`indices` 0 2 3 5 6 7 sentinelle $= np = 7$
0 1 2 3 4 5
**indices[s]** pointe le début de la tranche de la salle $s$

**Figure 4** – Anatomie de la représentation CSR de la question 12. Les tableaux `sorties` et `couts`
sont alignés case à case; `indices` découpe ces $n_{p} = 7$ cases en $n_{s} = 5$ tranches consécutives,
éventuellement vides. La sentinelle `indices[5]` évite tout cas particulier sur la dernière salle.

**Commentaire du correcteur.** La question est un test de lecture de la définition, et je la crois
plus dangereuse qu'elle n'en a l'air. Trois pièges : (i) lire $n_{s} = 6$ dans la longueur de `indices` au lieu
de $n_{s} = 5$ — la sentinelle est une case en trop; (ii) oublier que le graphe est orienté et dessiner une
arête unique entre 2 et 4 alors qu'il y a deux passages de coûts différents; (iii) associer les coûts aux
mauvais arcs, car `couts` est indexé comme `sorties`, non comme `indices`. Point de vigilance : faire
figurer le tableau de découpage avant le dessin. Il ne coûte rien, il rend le dessin vérifiable, et si le
dessin est raté il sauve la question.

**Question 13**

**Stratégie.** Quatre allocations, aucune initialisation de contenu — l'énoncé le dit explicitement.
Seule subtilité : `indices` a $n_{s} +1$ cases (sentinelle comprise), alors que `sorties` et `couts` en ont $n_{p}$.
Le champ `nb_salles`, lui, doit être renseigné : c'est la seule donnée sans laquelle la structure est
inexploitable.

**Rédaction.**
```
mondeCSR* mondeCSR_init(int ns, int np) {
```

`assert(ns >= 0 && np >= 0);`
```
mondeCSR* mc = malloc(sizeof(mondeCSR));
assert(mc != NULL);
mc->nb_salles = ns;
mc->indices = malloc((ns + 1) * sizeof(int)); /* sentinelle incluse */
mc->sorties = malloc(np * sizeof(int));
mc->couts = malloc(np * sizeof(int));
assert(mc->indices != NULL);
assert(np == 0 || (mc->sorties != NULL && mc->couts != NULL));
return mc;
}
```
Trois allocations de tableaux et une de structure : quatre appels à `malloc`, quel que soit le monde.
$\square$

**Commentaire du correcteur.** L'erreur que j'attends est `malloc(ns * ...)` pour `indices` : la
sentinelle disparaît, et le code des questions 14 à 17 lit alors une case hors du tableau pour la dernière
salle. C'est le genre de bogue qui ne se voit pas à la relecture et qui compromet toute la suite. Point
de vigilance : le champ `nb_salles`. Le sujet demande explicitement « une bonne initialisation des
structures »; oublier ce champ tout en écrivant trois `malloc` impeccables est une contradiction
visible. Le contraste avec la question 6 mérite une phrase : quatre blocs ici, contre $n_{s}+n_{p}+2$ là-bas.

**Question 14**

**Stratégie.** Toute l'idée de la représentation CSR est là : le degré est une différence d'indices, pas
un parcours. La sentinelle garantit que la formule vaut aussi pour la dernière salle.

**Rédaction.**
```
int mondeCSR_degre(mondeCSR* mc, int s) {
assert(mc != NULL && 0 <= s && s < mc->nb_salles);
return mc->indices[s + 1] - mc->indices[s];
}
```
Ll `i` e `n` a `d` ta `i` tb `c` rl `e` ae `s` na `[` uc `s` ha `+` e `1` $n$`]` d$-$ e $+$ s `i` $1$ `n` pc `d` aa `i` ss `c` sea `e` sg `s`.e `[` Cs `s` o`]` ms.oLprtl'eaaxcncittèsés $O$ àd $($ e `i` $1$ `n`$)$ `d`, $s$ `i` c `c` oe `e` ns `s` ttr `[` e `s` $\left[$ `+` $O$ `i1n` $($`]d` $d$ `i`$)$ e `c` sp `e` to `s` lu `[` icr `s` i`]` t `m` e$,$ `oin` c `n` a `dd` r `ei_` $s$ `cde` $\leq$ `esg[` $n$ `rs` $e_{s}$ `+`$-$ à `1]` l $1$ a$-$ dqoun $1$ ec $\right]$ s,t $s$ io $+$ dne $1$ 7. $\leq$ car $nd_{s}$ i,nea $\square$ tl

$s$

**Commentaire du correcteur.** Question en une ligne, à condition de résister à la tentation de
la boucle. Le point de vigilance véritable est la justification de l'accès à `indices[s+1]` : c'est là que
sert la sentinelle, et le dire explicitement montre que la structure est comprise. L'erreur que je crains
est le décalage d'une unité, `indices[s] - indices[s-1]`, qui produit le degré de la salle précédente
et déborde pour $s = 0$. Enfin, comparer les deux complexités $O(1)$ et $O(d)$ en une phrase prépare la
conclusion de la question 19 sans coûter de temps.

**Question 15**

**Stratégie.** La somme des degrés se télescope : $\sum_{s=0}^{ns-1}($ `indices[s+1]` $-$ `indices[s]`$) =$
`indices[` $n_{s}$`]` $-$ `indices[0]`. Comme `indices[0] = 0` par construction, la réponse est la sentinelle
elle-même. On obtient une fonction en temps constant.

**Rédaction.**
```
int mondeCSR_sommeDegres(mondeCSR* mc) {
assert(mc != NULL);
return mc->indices[mc->nb_salles] - mc->indices[0];
}
```
En effet, par télescopage,

$\sum_{s=0}^{ns-1}$ `mondeCSR_degre` $(mc,s) = \sum_{s=0}^{ns-1}\bigl($ `indices` $[s + 1] -$ `indices` $[s]\bigr)$

$=$ `indices` $[n_{s}] -$ `indices` $[0] = n_{p} - 0 = n_{p}.$

La complexité est $O(1)$, à comparer au $O(n_{s} + n_{p})$ de `monde_sommeDegres`. $\square$

**Remarque.** Écrire `mc->indices[0]` plutôt que la constante $0$ n'est pas de la coquetterie : cela
rend la fonction correcte même si l'on adoptait une convention où les passages ne commencent pas
à l'indice 0 (par exemple après un CSR construit par blocs). La version en boucle, `for (s = 0; s`
`< ns; s++) total += mondeCSR_degre(mc, s);`, est évidemment correcte aussi, mais en $O(n_{s})$ :
elle rate l'intérêt de la structure.

**Commentaire du correcteur.** Je vois ici la question la plus révélatrice du bloc : elle ne demande
aucune technique, seulement d'avoir compris ce que signifie la sentinelle. La réponse en boucle est
correcte et sera sans doute acceptée, mais la réponse en temps constant est celle que le contexte
du sujet — « une importance particulière sera accordée à la concision et à l'efficacité du code »
— appelle explicitement. Point de vigilance : justifier le télescopage en une ligne de calcul, sinon la
réponse ressemble à une devinette heureuse.

**Question 16**

**Stratégie.** Contrairement au degré, le coût total ne se télescope pas : il faut lire les $n_{p}$ cases de
`couts`. Mais on n'a plus besoin de la structure des tranches : un seul parcours linéaire du tableau
contigu suffit, et $n_{p}$ se lit dans la sentinelle.

**Rédaction.**
```
int mondeCSR_coutTotal(mondeCSR* mc) {
assert(mc != NULL);
int np = mc->indices[mc->nb_salles]; /* nombre total de passages */
int total = 0;
for (int k = 0; k < np; k++) {
total += mc->couts[k];
}
return total;
}
```
fLoermpeanrctouunrse epsatrtliictiitoencdaer $\left[$ t $0$ o$,$ u $nt_{p}k-\in1\right]\left[$. $0,$ C $no^{p}$ m$-$ pl $1$ e $\right]$ xiatépp $O$ a $($ r $n$ t $i_{p}$ e$)$ n,taàveecxaucnteamcceènst puanrefatirtaemncehnet :séleqsuetnratineclheens

mémoire. $\square$

**Commentaire du correcteur.** Le piège est ici l'excès de zèle : écrire une double boucle sur les
salles puis sur leurs tranches donne un code deux fois plus long, plus lent en pratique (le compteur
externe ne sert à rien) et strictement équivalent. Le sujet valorise la concision; la boucle simple est
la bonne réponse. Point de vigilance : ne pas coder en dur le nombre de passages, qui n'est pas un
champ de la structure — il se lit dans `indices[nb_salles]`, et c'est encore un usage de la sentinelle.
J'ajoute la même réserve qu'à la question 9 sur le débordement d'un `int`.

**Question 17**

**Stratégie.** La conversion consiste à concaténer, dans l'ordre des salles, les listes chaînées de passages sortants. Un unique compteur k parcourt les tableaux sorties et couts; avant de traiter la
salle `s`, on note dans `indices[s]` la valeur courante de `k`, ce qui est exactement la définition de la
structure. Le nombre total de passages, nécessaire à l'allocation, est fourni par `monde_sommeDegres`
(question 8).

**Rédaction.**
```
mondeCSR* monde_vers_CSR(monde* m) {
assert(m != NULL);
int ns = m->taille;
int np = monde_sommeDegres(m);
mondeCSR* mc = mondeCSR_init(ns, np);
int k = 0;
for (int s = 0; s < ns; s++) {
mc->indices[s] = k; /* debut de la tranche de s */
for (passage* p = m->salles[s]->passages; p != NULL; p = p->suivant) {
mc->sorties[k] = p->sortie;
mc->couts[k] = p->cout;
k++;
}
}
mc->indices[ns] = k; /* sentinelle : k vaut np */
return mc;
}
```
Correction. Montrons l'invariant : avant le traitement de la salle $s$, les cases $0$ à $k-1$ de `sorties`
et `couts` contiennent exactement les passages des salles $0$ à $s - 1$, dans l'ordre, et `indices` $[j]$ vaut
le début de la tranche de $j$ pour tout $j < s$. L'invariant est vrai pour $s = 0$ (rien n'est écrit, $k = 0$).
S'il est vrai avant l'itération $s$, l'affectation `indices[s] = k` pose le début de la tranche de $s$, puis
la boucle interne écrit les $deg^{+}(s)$ passages de $s$ aux cases $k,...,k + deg (s) - 1$ et laisse $k$ égal à
$k + deg^{+}(s)$ : l'invariant est rétabli pour $s + 1$. En sortie de boucle, $k =\sum_{s}^{+} deg^{+}(s) = n_{p}$ par la

question 8, ce qui est bien la valeur attendue de la sentinelle `indices[ns]`. $\square$

Complexité. $O(n_{s} + n_{p})$ en temps; la mémoire allouée est celle de la question 18. La structure `m`
est laissée intacte, ce qui est le comportement attendu d'une fonction de conversion (le libérer serait
une initiative dangereuse, l'appelant possède toujours `m`).

**Commentaire du correcteur.** C'est la première question de programmation vraiment sélective,
et je vois trois pièges bien distincts.
(i) Écrire `indices[s]` après la boucle interne plutôt qu'avant : on obtient alors la fin de la tranche,
décalage d'une salle sur tout le tableau.

(ii) Oublier la sentinelle `indices[ns] = k` : la dernière salle devient inutilisable, et toutes les fonctions des questions 14 à 16 lisent une case indéterminée.

(iii) Utiliser deux compteurs, l'un pour `sorties` et l'autre pour `couts` : ce n'est pas faux, mais c'est
le signe qu'on n'a pas vu que les deux tableaux sont alignés case à case, et cela double les risques
d'erreur.
Point de vigilance : ne pas recalculer $n_{p}$ par un parcours écrit à la main alors que la question 8 le
fournit — le sujet autorise à réutiliser les résultats précédents, s'en priver coûte du temps et des
lignes.

**Question 18**

**Stratégie.** Même méthode qu'à la question 10, mais la structure ne contient plus que trois pointeurs et un entier, et les tableaux sont d'entiers. On n'oublie pas la case sentinelle de indices.

**Rédaction.** Avec toujours 4 octets par entier et par pointeur :

`sizeof(mondeCSR)` $= 4 + 4 + 4 + 4 = 16$ octets$,$
$t_{r}\{_{ois p}\}_{o}\{_{inteu}\}_{rs} n_{b_}\{_{s}\}_{a}\{_{l}\}_{les}$

et les trois tableaux occupent respectivement $4(n_{s} + 1)$ octets pour `indices`, $4n_{p}$ pour `sorties` et
$4n_{p}$ pour `couts`. D'où

$M_{CSR}(n_{s},n_{p}) = 16 + 4(n_{s} + 1) + 4n_{p} + 4n_{p} = 4n_{s} + 8n_{p} + 20$ octets$.$

$\square$

**Commentaire du correcteur.** Question de vérification, où seuls deux détails peuvent coûter :
la case sentinelle (qui ajoute 4 octets et se néglige à tort) et le fait que `couts` a la taille de `sorties`,
non celle de `indices`. Point de vigilance : garder exactement la même convention qu'à la question
10 (structure comprise, terme constant conservé), faute de quoi la comparaison de la question 19
devient bancale.

**Question 19**

**Stratégie.** On compare terme à terme les deux expressions, puis on spécialise sous l'hypothèse
réaliste de la question 11 ( $n_{p} = 4n_{s}$) pour donner un chiffre parlant. On conclut enfin sur les aspects
que le seul décompte d'octets ne capture pas : nombre d'allocations et localité mémoire.

**Rédaction.** Les deux occupations sont

$M_{listes} = 12n_{s} + 12n_{p} + 8$ et $M_{CSR} = 4n_{s} + 8n_{p} + 20.$

Comparaison terme à terme. Le coût par salle passe de 12 à 4 octets (facteur 3 : on économise la
structure `salle` entière et le pointeur du tableau); le coût par passage passe de 12 à 8 octets (facteur
$3/2$ : on économise exactement le pointeur `suivant`, rendu inutile par la contiguïté). Précisément,

$M_{listes} - M_{CSR} = 8n_{s} + 4n_{p} - 12,$

quantité strictement positive dès que $2n_{s} + n_{p} \geq 4$, c'est-à-dire pour tout monde non trivial. La
représentation CSR est donc toujours la plus compacte.
Ordre de grandeur. Avec $n_{p} = 4n_{s}$ :

$M_{listes}$
$M_{listes} \simeq 60n_{s}, M_{CSR} \simeq 36n_{s}, \simeq \frac{60}{36} = \frac{5}{3} \simeq 1,7.$
$M_{CSR}$

On économise environ 40% de la mémoire. Dans les 64 Ko de la question 11, on passe d'environ
$1090$ salles à environ $1820$ salles.
Conclusion. Trois arguments s'ajoutent au décompte d'octets, tous décisifs dans le contexte du
sujet :
— nombre d'allocations : $n_{s} + n_{p} + 2$ appels à **malloc** pour les listes, contre 4 pour le CSR. Le
surcoût réel d'allocateur (en-têtes de blocs, arrondis) est donc négligeable en CSR et du même
ordre que la donnée pour les listes : l'écart effectif est bien supérieur au facteur $5/3$ calculé;

— localité mémoire : le parcours des passages d'une salle est séquentiel en CSR (une seule ligne
de cache pour quatre passages) alors qu'il saute d'un bloc à l'autre en listes chaînées. Sur les
machines des années 1990 comme aujourd'hui, c'est souvent un facteur plus important que le
nombre d'octets lui-même;

— le prix à payer : le CSR est une structure statique. Ajouter un passage impose de décaler les
tableaux, en $O(n_{s} + n_{p})$, alors qu'une liste chaînée l'insère en tête en $O(1)$. Le CSR convient
donc à un monde figé une fois pour toutes au chargement du niveau — exactement l'usage d'un
moteur de jeu rétro. $\square$

listes chaînées : $60ns + 8$
)st $1_{00,000} C_{budget de 64 Ko}^{SR : 36ns + 20}$
etc
o(
no $\frac{\simeq 1090}{\simeq 1820}$
it $5_{0,000}$
a
p
ucc
o

$0 0 200 400 600 800 1,000 1,200 1,400 1,600 1,800 2,000 2,200$

nombre de salles $n_{s}$ (avec $n_{p} = 4n_{s}$)

**Figure 5** – Occupation mémoire des deux représentations en fonction du nombre de salles, sous
l'hypothèse de quatre passages sortants par salle. Le budget de 64 Ko de la question 11 autorise
environ 1090 salles en listes chaînées contre environ 1820 en CSR, soit deux tiers de salles en plus
pour la même mémoire.

**Commentaire du correcteur.** La question dit « en tirer une conclusion » : une copie qui se
contente de réécrire les deux formules côte à côte ne répond pas. Le piège est de conclure trop vite
« le CSR est meilleur » sans quantifier ni nuancer. Ce que j'attends : le facteur $5/3$ sous l'hypothèse
$n_{p} = 4n_{s}$, et au moins une des trois remarques qualitatives ci-dessus — de préférence la troisième,
car reconnaître le coût de la structure choisie (rigidité) est ce qui distingue une analyse d'un slogan.
Point de vigilance : le rapport dépend de l'hypothèse faite sur $n_{p}/n_{s}$ ; le dire évite d'annoncer « 40%
» comme une vérité universelle.

**Question 20**

**Stratégie.** Il faut d'abord énoncer et justifier la propriété caractéristique du parcours en largeur : il
découvre les sommets par distance croissante en nombre d'arcs. On l'établit par l'invariant classique
sur la file, puis on remarque que l'arbre du parcours fournit, pour chaque sommet atteint, un chemin
de longueur minimale. Pour la seconde partie de la question, on cherche une hypothèse qui rende le
coût proportionnel au nombre d'arcs.

**Rédaction.** Notons $\ell(t)$ le nombre minimal de passages d'un chemin de $s$ à $t$ (bien défini pour
tout $t$ car le graphe est fortement connexe). Le parcours en largeur depuis $s$ marque les sommets et
les enfile; on associe à chaque sommet $u$ marqué la valeur `niv` $(u)$ = nombre d'arcs du chemin de
l'arbre du parcours reliant $s$ à $u$.
Invariant. À tout instant, la file contient des sommets dont les valeurs `niv` sont croissantes au
sens large et prennent au plus deux valeurs consécutives $d$ et $d + 1$.
Cet invariant est vrai initialement (la file ne contient que $s$, de niveau 0). S'il est vrai avant un
défilement, le sommet défilé $u$ a le niveau minimal $d$; ses voisins non encore marqués sont enfilés en
queue avec le niveau $d+1$, ce qui préserve la croissance et la propriété des deux valeurs consécutives.
Conséquence. Les sommets sont donc marqués par valeurs de `niv` croissantes. Montrons par
récurrence sur $d$ que tout sommet $u$ vérifiant $\ell(u) = d$ est marqué avec `niv` $(u) = d$. Pour $d = 0$,
seul $s$ convient. Supposons la propriété acquise jusqu'au rang $d - 1$ et soit $u$ tel que $\ell(u) = d$. Un
ocdhrueimdl évifinaluemtmianeunimtmadolei $s$ n $v$ s $\rightarrow$, $\ell$ o $($ u $\cdot u\cdot)$ b $\cdot$ i $\rightarrow=$ en $dvu$ c $\rightarrow$ aétra $u$ `n` it `i` v `v` édréiejfisàetm $\ell$ to $($ a $v$ ur$)$ jqo $=$ uuér $d$ s—$-$ lae $1$ lt,ondsogonunecnui $v$ rveedas'tuu,nmacathrtqeemiunétinapveleuffcsec `n` ttô `i` itf `v`, $($— $v$ va$)$ uo $=$ ut $d$ abu$-$ iepn $1$ lu; $u$ sloe $d$ srst;

marqué à cet instant avec `niv` $(u) = d$. Dans les deux cas `niv` $(u) = \ell(u) = d$.
Ainsi, pour chaque salle $t$, le chemin de $s$ à $t$ dans l'arbre du parcours en largeur utilise exactement
$\ell(t)$ passages, c'est-à-dire un nombre minimal de passages.
Cas où ces chemins sont aussi de coût minimal. Supposons que tous les passages aient le même
coût $c > 0$. Le coût d'un chemin est alors $c$ fois son nombre de passages; comme $c > 0$, l'application
« nombre de passages $\mapsto$ coût » est strictement croissante, donc minimiser le nombre de passages
revient exactement à minimiser le coût. Un parcours en largeur résout donc le problème du plus court
chemin dans un graphe à pondération uniforme. $\square$

**Remarque.** Le cas dégénéré $c$ variable est précisément l'objet des questions 21 à 23 : dès que deux
coûts diffèrent, le chemin le plus court en nombre de passages peut être arbitrairement plus cher que
le chemin optimal (voir la figure de la question 22).

**Commentaire du correcteur.** L'énoncé demande d'expliquer, pas seulement d'affirmer : une
copie qui écrit « le parcours en largeur explore par couches donc il donne le plus court chemin en
nombre d'arcs » a la bonne idée mais n'a rien démontré. Ce que j'attends au minimum : l'invariant
sur la file (deux niveaux consécutifs) et la remarque que chaque sommet n'est marqué qu'une fois,
au premier moment où il est atteint. Le piège de la seconde partie est de répondre « quand tous les
coûts valent 1 » : c'est correct mais inutilement restrictif; l'hypothèse exacte est coûts tous égaux à
une même constante $c > 0$, et la stricte positivité sert. Point de vigilance : le sujet précise que les
coûts sont strictement positifs. Ne pas s'en servir ici, c'est laisser passer l'occasion de montrer qu'on
a lu l'énoncé.

**Question 21**

**Stratégie.** Parcours en largeur standard sur la structure CSR, avec deux tableaux auxiliaires :
un tableau de marquage `vu` et le tableau `dist` demandé. La seule différence avec un parcours en
largeur ordinaire est que l'on n'accumule pas $1$ mais le coût `couts[k]` du passage emprunté —
ce qui, insistons, ne donne pas le coût minimal, mais le coût du chemin de l'arbre du parcours.
La file fournie a une capacité fixée à l'appel : comme chaque salle est enfilée au plus une fois,
`file_init(mc->nb_salles)` suffit.

**Rédaction.**
```
int* bfs_cout(mondeCSR* mc, int s) {
assert(mc != NULL && 0 <= s && s < mc->nb_salles);
```

`int n = mc->nb_salles;`
```
int* dist = malloc(n * sizeof(int));
bool* vu = malloc(n * sizeof(bool));
assert(dist != NULL && vu != NULL);
for (int u = 0; u < n; u++) { dist[u] = 0; vu[u] = false; }
```
```
file* f = file_init(n); /* une salle enfilee au plus une fois */
vu[s] = true;
file_enfile(f, s);
while (!file_vide(f)) {
int u = file_defile(f);
for (int k = mc->indices[u]; k < mc->indices[u + 1]; k++) {
int v = mc->sorties[k];
if (!vu[v]) {
vu[v] = true;
dist[v] = dist[u] + mc->couts[k];
file_enfile(f, v);
}
}
}
file_libere(f);
free(vu);
return dist; /* a liberer par l'appelant */
}
```
Justifications. La condition `!vu[v]` garantit qu'une salle est enfilée au plus une fois, donc la file
ne contient jamais plus de $n$ éléments et `dist[v]` n'est écrit qu'une seule fois : c'est bien le coût
du chemin de l'arbre du parcours. Le tableau auxiliaire `vu` est libéré, la file aussi; seul `dist` survit,
comme demandé. La boucle principale défile chaque salle au plus une fois et examine chaque passage
au plus une fois : la complexité est $O(n_{s} + n_{p})$ en temps et $O(n_{s})$ en mémoire auxiliaire.
Cas dégénérés. Comme le graphe est supposé fortement connexe, toutes les salles sont atteintes
et `dist` est intégralement renseigné. Si l'on voulait lever cette hypothèse, il faudrait initialiser `dist`
à une valeur sentinelle (un entier très grand, la constante `INT_MAX` de `<limits.h>` n'étant pas au
nombre des en-têtes supposés inclus) et non à $0$, sans quoi une salle inatteignable serait créditée
d'une distance nulle. $\square$

**Commentaire du correcteur.** Trois pièges de programmation, tous classiques mais tous fatals.
(i) Marquer $v$ au défilement plutôt qu'à l'enfilement : une même salle peut alors être enfilée plusieurs
fois, la file déborde — elle n'a que $n$ places — et le parcours n'est plus en largeur. (ii) Oublier
`vu[s] = true` avant la boucle : $s$ peut être ré-enfilé et son `dist` écrasé par une valeur non nulle.
(iii) Confondre l'indice $k$ dans les tableaux et l'indice $v$ de la salle : `mc->couts[v]` au lieu de
`mc->couts[k]` est une erreur qui compile parfaitement. Point de vigilance : le sujet insiste sur la
gestion mémoire; libérer `vu` et la file, et signaler d'une ligne que `dist` est à la charge de l'appelant,
est exactement ce qu'il demande.

**Question 22**

**Stratégie.** Une seule idée : `dist[u]` n'est pas un nombre abstrait, c'est le coût d'un chemin
effectivement construit. Le coût minimal étant un minimum sur un ensemble de chemins qui contient
celui-là, l'inégalité est immédiate. Il reste à vérifier que ce minimum existe.

**Rédaction.** Notons $\delta(s,u)$ le coût minimal d'un chemin de $s$ à $u$.

Existence du minimum. Le graphe étant fortement connexe, l'ensemble $\mathcal{C}(s,u)$ des chemins de
$s$ à $u$ est non vide. Les coûts étant strictement positifs, tout chemin passant deux fois par un
même sommet a un coût strictement supérieur à celui du chemin obtenu en supprimant le circuit
intermédiaire : le coût minimal, s'il est atteint, l'est sur un chemin élémentaire. Or il n'y a qu'un
nombre fini de chemins élémentaires (au plus $n_{s}!$), donc $\delta(s,u)$ est un minimum sur un ensemble fini
non vide : il existe.
Majoration. La fonction `bfs_cout` construit, pour chaque $u$, le chemin $P_{u}$ de $s$ à $u$ dans l'arbre
du parcours en largeur, et `dist[u]` est exactement le coût de $P_{u}$ (récurrence immédiate sur l'ordre
de marquage : `dist` $[s] = 0$, et `dist` $[v] =$ `dist` $[u]+ c(u,v)$ lorsque $v$ est découvert depuis $u$). Comme
$P_{u} \in \mathcal{C}(s,u)$,
$\delta(s,u) = min cout(P) \leq cout(P_{u}) =$ `dist` $[u].$
$P\in\mathcal{C}(s,u)$
Donc `dist[u]` est bien un majorant du coût minimal d'un chemin de $s$ à $u$. $\square$

**Remarque.** La majoration peut être arbitrairement mauvaise. Sur le graphe de la figure ci-dessous,
loepptiamrcaolu $0$ rs $\rightarrow$ en $1$ la $\rightarrow$ rge $2$ urnetrcoouûvteepqouuer 2la. Lsaellrea2ppleorcthe `d` m `is` in `t` $[2$ d$]$ i$/$ re $\delta$ c $($ t $0,02)\rightarrow=2$, $M$ d$/$ e $2$ conû'ets $M$ t b,oarlnoérspqaurerileenc.hCem'eisnt

précisément la raison d'être de la question 23.

1
**parcours en largeur : dist** $[2] = M$
**1 1 coût minimal :** $\delta(0,2) = 2$
0 $M$ 2 **majoration valide, mais de qualité** $M/2$

**chemin optimal (2 passages)**

ce **F** os **i** tû **g** tb **u** i $M$ **r** en **e** ua **6** nrb–mitLraeajioprreaamrncetonu—trsgcre'aennstldalrepglceuoutûrôttpdrqi'uvueinlélvgerieadiéletcohnueomrmpinbarr—eladmesaapilaslesus1an,gmedsea:jcoiolrûartentt2ie.snaLtnasl'vgaaarclreadunirtrieqecutd'ie $0$ l qr $\rightarrow$ uena $2$ vliotdéiee.

**Commentaire du correcteur.** Question courte, mais où l'on peut se noyer. Le piège est de vouloir
démontrer quelque chose de compliqué, alors que l'argument tient en une phrase : un minimum est
inférieur à n'importe quelle valeur de l'ensemble, et `dist[u]` est une de ces valeurs. L'erreur de fond
que je crains est l'inversion du sens de l'inégalité (croire que le parcours en largeur minore). Point
de vigilance, et il vaut des points : dire d'où vient l'existence du minimum. C'est la stricte positivité
des coûts et la forte connexité, toutes deux explicitement posées par l'énoncé — une hypothèse posée
par un énoncé sert toujours quelque part.

**Question 23**

**Stratégie.** L'énoncé impose deux choses : partir du tableau `dist` calculé par `bfs_cout`, et traiter
tous les sommets (pas d'arrêt sur une cible $t$). Le tas fourni n'offre pas d'opération de diminution
de priorité : on emploie donc la variante « à suppression paresseuse », où l'on ré-empile un sommet
chaque fois que sa distance diminue, et où l'on ignore à la sortie les sommets déjà traités.
Point crucial, développé dans le commentaire : puisque `dist` est initialisé par des valeurs finies,
toutes les salles sont déjà « découvertes » au sens de l'énoncé, et doivent donc toutes être empilées
au départ, exactement comme dans la formulation classique de Dijkstra où la file de priorité contient
dès le début tous les sommets avec la priorité $+\infty$.

**Rédaction.**

```
void dijkstra(mondeCSR* mc, int s, int* dist) {
assert(mc != NULL && dist != NULL && 0 <= s && s < mc->nb_salles);
int n = mc->nb_salles;
bool* traite = malloc(n * sizeof(bool));
assert(traite != NULL);
```
`tasMin* tm = tasMin_init();`
`dist[s] = 0;`
```
for (int u = 0; u < n; u++) { /* toutes deja decouvertes */
traite[u] = false;
tasMin_empile(tm, u, dist[u]);
}
while (!tasMin_vide(tm)) {
int u = tasMin_depile(tm);
if (traite[u]) { continue; } /* entree perimee : on l'ignore */
traite[u] = true;
for (int k = mc->indices[u]; k < mc->indices[u + 1]; k++) {
int v = mc->sorties[k];
int d = dist[u] + mc->couts[k];
if (d < dist[v]) {
dist[v] = d;
tasMin_empile(tm, v, d); /* pas de decrease-key */
}
}
}
tasMin_libere(tm);
free(traite);
}
```
Correction. Posons deux invariants, vrais à tout instant de l'exécution :
(I1) pour toute salle $u$, `dist` $[u]$ est le coût d'un chemin effectif de $s$ à $u$; en particulier `dist` $[u] \geq$
$\delta(s,u)$;

(I2) pour toute salle $u$ non encore traitée, le tas contient une entrée pour $u$ de priorité exactement
`dist` $[u]$.
(s `d` Ia `i` 1l `s` l)e `t` se $[u$ sst$]$ o $+$ nvt $c$ r $($ ea $u$ mi$,$ à $v$ p$)$ illpé'iernsoi,tloieantlgisseeauctiononncshepermavreinclaaerffqceuhcetasiqftuipoeanrd2uim2n,ianerutct.iso(eIn2c)doeenss `d` te `i` vr `s` vr `t` ae $[$ i $v$ cà$]$ alsr''iantcoitcuioatmelispmaatigisoneneàpdu'juoisnuqreume `di` tpo `s` ilu `t` et $[$ m $v$ es$]$ enl $\leftarrow$ ets.

Montrons qu'au moment où une salle $u$ est traitée (premier dépilement), on a **dist** $[u] = \delta(s,u)$.
Raisonnons par l'absurde et considérons le premier dépilement pour lequel `dist` $[u] > \delta(s,u)$. Soit
$P = (s = v_{0},v_{1},...,v_{k} = u)$ un chemin optimal, de coût $\delta(s,u)$. Soit $i$ le plus petit indice tel que $v_{i}$
ne soit pas encore traité ( $i$ existe car $u = v_{k}$ ne l'est pas). Comme $v_{0} = s$ a été traité en premier —
sa priorité initiale `dist` $[s] = 0$ est strictement minimale, les coûts étant strictement positifs — on a
q $i$ dui $\geq$ seta $1$ `d` n. `i` cL `s` ee `t` sn $[v$ o $s_{j}$ na$]$ lleoeupstt $v$ ia $m^{0}$ t$,$ at$.$ el$.$ ei$.$ n:$,$ t $v$ ts $o^{i-}$ a $u^{1}$ tvesaolsenautllretrdtaériafitiénteiétsei,vadevoa $\delta$ nn $($ c $s$ t$,$ p $uv$ o$,_{j}$ u$)$ dro(cenhncaeeqnffueepta $ju$ r $<$ tiecs $i$ utll'ilaearrcp $v$ r $v$ e$,^{j}$ mv $\rightarrow$ iéèrri $v$ e $fi^{j}a^{+}$ si $a^{1}$ tlla `d` e `i` ét `s` tr `t` éa $[$ ir $v$ teél$]$ eâ $=$ cahv $\delta$ ée $($ ca $s$ p$,$ u $v$ rnèes$)$

$j j j$
à son traitement, et cette valeur n'a pu ensuite ni croître ni descendre sous $\delta(s,v_{j})$). Une récurrence
immédiate sur $j \leq i$ donne alors

`dist` $[v_{j}] \leq$ `dist` $[v_{j-1}] + c(v_{j-1},v_{j}) = \delta(s,v_{j-1}) + c(v_{j-1},v_{j}) = \delta(s,v_{j}),$

la dernière égalité venant de ce que tout préfixe d'un chemin optimal est optimal. Avec (I1),
`dist` $[v_{i}] = \delta(s,v_{i})$. Or, les coûts étant positifs, $\delta(s,v_{i}) \leq \delta(s,u) <$ `dist` $[u]$. Par (I2), le tas contient

une entrée pour $v_{i}$ de priorité $\delta(s,v_{i}) <$ `dist` $[u]$ : le dépilement aurait rendu $v_{i}$, ou une salle de
priorité encore plus faible, et non $u$. Contradiction. $\square$

Complexité. Chaque salle est empilée une fois à l'initialisation, puis au plus une fois par diminuttiootnaldeestsa $O$ d $\bigl($ i $($ s $n$ tan $+$ ce $n$, d$)$ o $lo$ n $g$ c $(n$ au $+$ pl $n$ us$)1\bigr) +$ en $d$ t $e$ e $gm^{-}$ p $(u$ s$)$ etfo $O$ is $($: $n$ le $+$ ta $n$ s c$)$ oenntimenétmaouirpel.us $n_{s} + n_{p}$ entrées. Le coût

$s p s p s p$

**Commentaire du correcteur.** C'est la question la plus subtile de la partie 2, et je crois le piège
largement invisible. La transposition naïve consiste à garder le squelette habituel de Dijkstra —
n'empiler que $s$ au départ, puis n'empiler $v$ que lorsque `dist` $[v]$ diminue strictement — en remplaçant
seulement l'initialisation à $+\infty$ par le tableau du parcours en largeur. **Cette version est fausse.**
Sur le graphe de la figure de la question 22 avec $M = 5$, le parcours en largeur donne `dist` $= (0,1,5)$.
eOmnpeilmép; iolen $(0$ re$,$ l $0$ â$)$ c,hoen $0$ dé $\rightarrow$ pile $2$ 0:, $d$ on $=$ rel $5$ âcnh'ees $0$ t $\rightarrow$ pa $1$ s : $<d 5=$, $1$ donn'ecst2pna'ses $<$ t `d` ja `i` m `st` a $[$ i $1$ s$]$ e $=$ m $1$ p,ildéo. nLce1tnas'esetstjavmidaeis,

l'algorithme s'arrête et laisse `dist` $[2] = 5$ au lieu de $2$.
La raison profonde est que l'initialisation par $+\infty$ joue deux rôles à la fois dans Dijkstra :
elle marque « sommet non atteint » et elle garantit que toute première relaxation est strictement
améliorante, donc empile le sommet. En remplaçant $+\infty$ par une valeur finie, on conserve le second
rôle mais on détruit le premier. Le remède est celui de l'énoncé lui-même, lu littéralement : ces
sommets sont déjà découverts, donc déjà dans la file de priorité. La boucle d'initialisation qui empile
les $n$ salles est la seule ligne qui distingue une réponse juste d'une réponse fausse.
Deux points de vigilance secondaires. Le test `if (traite[u]) continue;` est indispensable en
l'absence d'opération de diminution de priorité : sans lui, les arcs sortants d'une même salle sont
relâchés plusieurs fois, ce qui reste correct mais fait perdre la complexité annoncée — et il doit
figurer avant le marquage `traite[u] = true`, sinon l'entrée périmée re-marque une salle déjà traitée.
Une réserve de périmètre sur son écriture : l'annexe A du programme MPI ne liste, parmi les
ruptures de boucle, que `break` — `continue` n'y figure pas. Il est du C parfaitement standard,
mais pour rester strictement dans la liste on remplace la ligne par une conditionnelle englobante,
`if (!traite[u]) { ... }`, qui encadre le marquage et la boucle de relâchement sans rien changer
d'autre. Enfin, `dist[s] = 0` est déjà garanti par `bfs_cout`; le réaffirmer ne coûte rien et protège
d'un appel mal formé.
Contrôle par exécution. Le code ci-dessus, complété par des implémentations jouets de la file et
du tas, a été compilé ( `gcc -std=c99 -Wall -Wextra`) et exécuté. Sur le monde de la question 12,
`bfs_cout(mc,0)` rend $(0,2,3,5,6)$ et `dijkstra` ne le modifie pas (le parcours en largeur était déjà
c `b` oep `f` t `s` tti `_` em `c` qa `o` ul `u`)e `t`;strsieuonnrdlde $($ e $0$ mm$,1$ ao $0$ nn $0$ dd$,$ e $1$ e.$)$ àettr `d` o `i` i `j` s `k` s `s` a `t` ll `r` e `a` s c $0$ or $\rightarrow$ rige $1$ edne $(0$ c$,$ o $2$ û$,$ t $1$ 1$)$,0c0e, q $0$ u $\rightarrow$ i ex $2$ erdcee pcroéûctisé1meetnt $2$ la $\rightarrow$ co $1$ rrdeceticoonûtqu1e,
## Partie 3 — Recherche rapide d'un chemin avec heuristique

**Question 24**

**Stratégie.** L'énoncé indique la méthode : raisonnement par l'absurde, en s'appuyant sur le critère
d'extraction `dist` $[u] + h(u)$ et sur l'admissibilité. Le schéma est le même qu'à la question 23, avec
un ingrédient supplémentaire : sur un chemin optimal, l'admissibilité permet de majorer la priorité
d'un sommet intermédiaire par $\delta(s,t)$. Il faut isoler ce point comme un lemme, car il resservira mot
pour mot à la question 33.

**Rédaction.** Notons $f(u) =$ `dist` $[u] + h(u)$ la priorité, $\delta = \delta(s,t)$ le coût minimal, et plaçons-nous
à l'instant précis où $t$ est extraite de la file de priorité. Rappelons que `dist` $[u]$ est toujours le coût
d'un chemin effectif de $s$ à $u$, donc `dist` $[u] \geq \delta(s,u)$.

**Lemme (sommet frontière).** Soit $P = (s = v_{0},...,v_{k} = t)$ un chemin optimal et soit $v_{i}$ le sommet
de $P$ d'indice minimal encore présent dans la file de priorité. Alors **dist** $[v_{i}] = \delta(s,v_{i})$.
Preuve. Un tel $i$ existe puisque $t$ est dans la file. Comme $s$ est le premier sommet extrait (c'est le
seul présent au départ), $i \geq 1$. Pour $j < i$, le sommet $v_{j}$ n'est plus dans la file : il a donc été extrait
après la dernière modification de `dist` $[v_{j}]$ (toute modification provoque une insertion), et ses arcs
sortants ont été relâchés avec la valeur courante de `dist` $[v_{j}]$. On en déduit par récurrence sur $j \leq i$ :

`dist` $[v_{0}] = 0 = \delta(s,v_{0}),$ `dist` $[v_{j}] \leq$ `dist` $[v_{j-1}] + c(v_{j-1},v_{j}) \leq \delta(s,v_{j-1}) + c(v_{j-1},v_{j}) = \delta(s,v_{j}),$

la dernière égalité parce qu'un préfixe de chemin optimal est optimal. Comme par ailleurs `dist` $[v_{i}] \geq$
$\delta(s,v_{i})$, il y a égalité. $\blacksquare$

**Démonstration de la question, par l'absurde.** Supposons `dist` $[t] > \delta$ à l'instant où $t$ est
extraite. Soit $P$ un chemin optimal et $v_{i}$ le sommet frontière du lemme. Alors :

$f(v_{i}) =$ `dist` $[v_{i}] + h(v_{i})$ définition de la priorité
$= \delta(s,v_{i}) + h(v_{i})$ lemme
$\leq \delta(s,v_{i}) + \delta(v_{i},t)$ admissibilité de $h$
$= \delta(s,t) = \delta v_{i}$ est sur un chemin optimal de $s$ à $t.$

Par ailleurs $h(t) = 0$ par hypothèse, donc $f(t) =$ `dist` $[t] > \delta \geq f(v_{i})$. Comme $v_{i}$ est encore dans la
file de priorité avec la priorité $f(v_{i})$, l'extraction du minimum aurait dû rendre $v_{i}$ (ou un sommet
de priorité encore plus faible) plutôt que $t$ : contradiction avec le fait que c'est $t$ qui est extraite.
Donc `dist` $[t] \leq \delta$ ; comme `dist` $[t]$ est le coût d'un chemin effectif de $s$ à $t$, on a aussi `dist` $[t] \geq \delta$.
Finalement **dist** $[t] = \delta(s,t)$ : le chemin reconstruit à partir du tableau est de coût minimal. $\square$

sommets déjà extraits sommets encore dans la file
arcs sortants relâchés

$s v1 v2 vi \cdot\cdot\cdot t$

**di** $f$ **s** $($ **t** $v[v_{i})^{i}]\leq=\delta\delta\left(ss,,tv)^{i}) f(t) =$ **dist** $[t]$

**Figure 7** – Le lemme du sommet frontière. La ligne pointillée sépare, le long d'un chemin optimal,
les sommets déjà extraits (grisés, dont les arcs sortants ont été relâchés) des sommets encore présents
dans la file de priorité. Le premier sommet à droite de cette frontière porte une distance déjà exacte,
et l'admissibilité borne sa priorité par $\delta(s,t)$ : il aurait donc été extrait avant $t$ si $t$ n'était pas
optimale.

**Commentaire du correcteur.** Question difficile, et je pense qu'elle sépare franchement. Le piège
majeur est de croire que « le sommet extrait a toujours une distance définitive » — c'est vrai pour
Dijkstra et pour $A^{\ast}$ monotone (question 27), mais faux pour $A^{\ast}$ seulement admissible, où un sommet
peut être rouvert. Une preuve qui s'appuie sur cette propriété non démontrée est donc circulaire. La
parade est exactement le lemme ci-dessus : on ne parle pas du sommet extrait, on parle du premier
sommet du chemin optimal resté dans la file, et l'on n'a alors besoin d'aucune hypothèse sur les
sommets déjà sortis, sinon que leurs arcs ont été relâchés. Trois points de vigilance : utiliser $h(t) = 0$
(sans quoi $f(t) /=$ `dist` $[t]$ et la contradiction n'a pas lieu), utiliser l'additivité $\delta(s,v_{i})+\delta(v_{i},t) = \delta(s,t)$
valable parce que $v_{i}$ est sur un chemin optimal, et énoncer où sert l'admissibilité — l'énoncé le
demande explicitement.

**Question 25**

**Stratégie.** Chercher la spécialisation de $A^{\ast}$ qui redonne Dijkstra, puis vérifier que l'heuristique
correspondante satisfait bien l'hypothèse de la question 24.

**Rédaction.** L'algorithme de Dijkstra est l'algorithme $A^{\ast}$ appliqué avec l'heuristique nulle :

$h_{0} : u \mapstochar-\rightarrow 0.$

En effet, la priorité d'insertion de $A^{\ast}$ est alors `dist` $[u] + h_{0}(u) =$ `dist` $[u]$, qui est exactement la
priorité de Dijkstra; le reste des deux algorithmes est identique.
Or $h_{0}$ est admissible : les coûts étant strictement positifs, $\delta(u,t) \geq 0 = h_{0}(u)$ pour toute salle
$u$, et $h_{0}(t) = 0$ comme requis. Le raisonnement de la question 24 s'applique donc mot pour mot
à Dijkstra et prouve que, dès que $t$ est extraite de la file de priorité, `dist` $[t] = \delta(s,t)$ : le chemin
obtenu par Dijkstra est de coût minimal. $\square$

**Remarque.** $h_{0}$ est même monotone : $h_{0}(u) = 0 \leq c + 0 = c + h_{0}(v)$ pour tout passage de coût
$c > 0$. La question 27 montrera donc en prime la propriété bien connue de Dijkstra : un sommet
extrait de la file a une distance définitive et n'est jamais rouvert.

**Commentaire du correcteur.** Question courte qui ne demande qu'une phrase, mais une phrase
précise. Le piège est de se contenter de « les deux algorithmes se ressemblent » ou « $A^{\ast}$ généralise
Dijkstra » : il faut nommer l'heuristique $h \equiv 0$ et surtout vérifier son admissibilité, sinon la question
24 ne s'applique pas et le raisonnement s'effondre. C'est un cas d'école de la règle « vérifier les
hypothèses du théorème invoqué ». Point de vigilance : la vérification de $h_{0}(t) = 0$, qui est immédiate
mais fait partie de la définition d'une heuristique dans cet énoncé.

**Question 26**

**Stratégie.** L'énoncé indique la méthode attendue : suivre un chemin et télescoper une chaîne
d'inégalités. On applique la définition de la monotonie à chaque arc d'un chemin optimal de $u$ à $t$,
et l'on somme.

**Rédaction.** Soit $h$ une heuristique monotone et soit $u$ une salle quelconque.
Cas dégénéré. Si $t$ n'est pas atteignable depuis $u$, alors $\delta(u,t) = +\infty$ et l'inégalité $h(u) \leq \delta(u,t)$
est trivialement vraie. On suppose donc désormais $t$ atteignable depuis $u$, ce qui est de toute façon
garanti par la forte connexité du monde.
Cas général. Soit $P = (u = w_{0},w_{1},...,w_{k} = t)$ un chemin optimal de $u$ à $t$, et notons $c_{j}$ le
c $w$ oût d $\rightarrow$ u $w$ pasdsaognene $w,_{j}p_{-}o_{1}$ ur $\rightarrow$ to $w$ u $t_{j}$, $j$ d $\in$ e $\left[$ s $1$ o$,$ r $k$ te $\right]$ q: ue $\delta(u,t) = \sum_{j=1}^{k} c_{j}$. La monotonie appliquée au passage

$j-1 j$
$h(w_{j-1}) \leq c_{j} + h(w_{j}).$

Montrons par récurrence descendante sur $j$ que $h(w_{j}) \leq \sum_{l=j+1}^{k} c_{l} + h(w_{k})$. C'est vrai pour $j = k$
(la somme est vide et $h(w_{k}) \leq h(w_{k})$). Si c'est vrai au rang $j$, alors

$h(w_{j-1}) \leq c_{j} + h(w_{j}) \leq c_{j} + \sum_{l=j+1}^{k}c_{l} + h(w_{k}) = \sum_{l=j}^{k}c_{l} + h(w_{k}),$

ce qui est la propriété au rang $j - 1$. En particulier, pour $j = 0$ :

$h(u) = h(w_{0}) \leq \sum_{l=1}^{k}c_{l} + h(w_{k}) = \delta(u,t) + h(t) = \delta(u,t),$

puisque $h(t) = 0$ fait partie de la définition d'une heuristique monotone. Toute heuristique monotone
est donc admissible. $\square$

**Remarque.** La réciproque est fausse : la monotonie est strictement plus forte que l'admissibilité.
SCpuaosrmmlmeoegnr $\delta$ oa $($ tp $s$ oh$,$ n $t$ ee$)$ à: $=$ tler $2$ opeisatss $\delta$ sa $($ al $a$ gl$,$ ee $t$ s$)ss=\rightarrow\rightarrow1a$, $a$ cde(etctoceûohtûet1u)1riesettxi $a$ qigu $\rightarrow$ eerae $t$ istt(c $h$ ao $($ dû $s$ m$)$ ti $\leq$ 1s)s,i $1$ bp $+$ leos( $h$ o $2($ n $a\leq$ s$)$, $h2$ s $($ oe $s$ it$)$ t $0=2\leq\leq2$, $11h$),. $(a$ Ece$)$ ll $=$ equn $0$ i'eeessttt $h$ pfa $($ o $t$ uu$)$ xr $=$ t.an $0$ t.

**Commentaire du correcteur.** Question de rédaction pure, à mon avis très accessible — mais
où la moitié du travail est de choisir le bon chemin. L'erreur que j'attends est d'appliquer la chaîne
d'inégalités à un chemin quelconque de $u$ à $t$ : on obtient alors $h(u) \leq cout(P)$ pour ce chemin-là, ce
qui ne donne pas $h(u) \leq \delta(u,t)$ sans un passage à la borne inférieure. Prendre d'emblée un chemin
optimal évite toute discussion. Second piège : oublier d'utiliser $h(t) = 0$, qui est la moitié de la
définition de la monotonie et sans laquelle la conclusion est fausse. Point de vigilance : traiter le cas
$t$ inatteignable en une ligne, même s'il est exclu par l'énoncé — c'est gratuit et cela montre qu'on
sait où l'hypothèse sert.

**Question 27**

**Stratégie.** Deux propriétés distinctes sont demandées, et la seconde découle de la première. On
démontre d'abord que, sous monotonie, la distance d'un sommet est définitive au moment de son
extraction — l'argument est celui de la question 24, mais appliqué à un sommet $u$ quelconque, ce
qui exige de remplacer l'admissibilité par sa version « locale », c'est-à-dire l'inégalité triangulaire
$h(v) \leq \delta(v,u) + h(u)$ que la monotonie fournit. On en déduit ensuite qu'aucune réinsertion n'est
possible, et l'on chiffre le gain.

**Rédaction. (a) La distance d'un sommet extrait est définitive.**
Commençons par étendre la chaîne d'inégalités de la question 26 : le même télescopage, appliqué
à un chemin optimal de $v$ à $u$ (au lieu de $v$ à $t$), donne pour tous sommets $v,u$

$h(v) \leq \delta(v,u) + h(u).$ ( $\star$)

Soit maintenant $u$ un sommet extrait de la file, et supposons par l'absurde `dist` $[u] > \delta(s,u)$. Soit
$P$ un chemin optimal de $s$ à $u$ et $v_{i}$ son sommet frontière au sens du lemme de la question 24 :
`dist` $[v_{i}] = \delta(s,v_{i})$. Alors

$(\star)$
$f(v_{i}) = \delta(s,v_{i}) + h(v_{i}) \leq \delta(s,v_{i}) + \delta(v_{i},u) + h(u) = \delta(s,u) + h(u) <$ `dist` $[u] + h(u) = f(u),$

où l'égalité centrale utilise que $v_{i}$ est sur un chemin optimal de $s$ à $u$. Le sommet $v_{i}$ étant encore
dans la file avec la priorité $f(v_{i}) < f(u)$, l'extraction n'aurait pas rendu $u$ : contradiction. Donc
`dist` $[u] = \delta(s,u)$ dès la première extraction de $u$ : la valeur **dist** $[u]$ est définitive.

**(b) Aucune réinsertion n'est nécessaire.**
Une réinsertion de $u$ se produirait si une relaxation ultérieure donnait `dist` $[w]+c(w,u) <$ `dist` $[u]$
pour un sommet $w$ extrait après $u$. C'est impossible : `dist` $[w]+c(w,u) \geq \delta(s,w)+c(w,u) \geq \delta(s,u) =$
`dist` $[u]$ d'après (a), la deuxième inégalité étant l'inégalité triangulaire sur les plus courts chemins.
On peut donc marquer $u$ comme fermé au moment de son extraction et ignorer toute relaxation
ultérieure vers $u$, sans rien perdre.

**(c) Conséquences pratiques.** Trois, et elles sont substantielles :

— cfooims,pdle'xoiùté $O$ g $\bigl($ a $($ r $n$ ant $+$ ie $n$: $)$ ch $lo$ a $g$ q $n$ ue $\bigr)$,solma mmeêtmne'ebsotrdnéeveqluoeppDéijqkust'uran.eSfaoniss emt ocnhoatqouneiea,rucnresloâmchméeqtup'uenuet
$s p s$
être rouvert plusieurs fois et le nombre de développements n'est plus polynomialement borné en
général;

— arrêt anticipé licite : les priorités $f$ des sommets extraits forment une suite croissante (conséquence
directe de (a) et de $(\star)$), on peut donc s'arrêter dès que $t$ est extraite sans craindre de trouver
mieux plus tard;

— économie de mémoire : l'ensemble des sommets fermés se code par un simple tableau de booléens,
et l'on n'a jamais à stocker plusieurs entrées par sommet dans le tas — argument décisif dans les
64 Ko de la question 11. $\square$

**Commentaire du correcteur.** À mon sens la question la plus conceptuelle du sujet. Le piège est
de la traiter par analogie (« c'est comme Dijkstra ») sans voir où l'analogie a besoin de la monotonie :
c'est exactement dans l'inégalité $(\star)$, qui est l'inégalité triangulaire de $h$ le long des plus courts
chemins et qui n'a aucune raison d'être vraie pour une heuristique seulement admissible. L'erreur
que j'attends est de confondre les deux hypothèses et d'écrire une preuve valable pour l'admissibilité
seule — elle donnerait alors la propriété (a), qui est fausse dans ce cadre. Point de vigilance : la
question demande explicitement deux choses (distance définitive et absence de réinsertion); elles
sont liées mais distinctes, il faut les traiter séparément et dire que la seconde découle de la première.

**Question 28**

**Stratégie.** Question de discussion : répondre point par point aux deux tirets de l'énoncé, en
s'appuyant sur la question 25 ( $h \equiv 0$) pour formuler l'écart. Un schéma vaut ici mieux qu'un
paragraphe.

**Rédaction.** Valeur d'extraction. Dijkstra extrait la salle de coût accumulé **dist** $[u]$ minimal : il ne
mesure que ce qui est derrière lui. $A^{\ast}$ extrait la salle de $f(u) =$ **dist** $[u] + h(u)$ minimal, c'est-à-dire
d'estimation du coût total du meilleur chemin de $s$ à $t$ passant par $u$ : il mesure ce qui est derrière
et une estimation de ce qui reste devant.
Effet sur l'exploration. Dijkstra explore par « cercles concentriques » de rayon croissant autour
de $s$ : l'ensemble des salles développées avant $t$ est exactement $\{u : \delta(s,u) < \delta(s,t)\}$, boule de rayon
$\delta(s,t)$ pour la distance du graphe. Cet ensemble ne dépend en rien de la position de $t$ : la destination
n'intervient que comme critère d'arrêt. $A^{\ast}$ développe au plus les salles telles que $f(u) < \delta(s,t)$,
c'est-à-dire $\delta(s,u) + h(u) < \delta(s,t)$ : la boule est déformée en une région allongée en direction de $t$.
Une salle située « du mauvais côté » de $s$ a un $h$ grand, donc une priorité repoussée en fin de file, et
sera souvent jamais développée.
Cas limites. Avec $h \equiv 0$ on retrouve exactement Dijkstra (question 25) : aucun guidage. Avec
$h = \delta(\cdot,t)$, heuristique parfaite, $f$ est constante égale à $\delta(s,t)$ le long du chemin optimal et strictement
supérieure ailleurs : $A^{\ast}$ ne développe que les salles du chemin optimal. Plus $h$ est proche de $\delta(\cdot,t)$
par valeurs inférieures, plus $A^{\ast}$ est informé et moins il explore. $\square$

direction de $t$

$s t s t s t$

Dijkstra $A^{\ast}$ ( $h$ admissible) $A^{\ast}$ pondéré ( $w > 1$)
$f =$ `dist` $f =$ `dist` $+ h f =$ `dist` $+ w h$
boule de rayon $\delta(s,t)$ boule déformée vers $t$ région resserrée

**Figure 8** – Zones de salles développées avant l'extraction de $t$, pour les trois algorithmes. Dijkstra
ignore la destination et développe toute la boule de rayon $\delta(s,t)$; $A^{\ast}$ déforme cette boule vers $t$; $A^{\ast}$
pondéré la resserre encore en abandonnant l'optimalité exacte au profit d'une garantie à un facteur
$w$ près.

**Commentaire du correcteur.** L'énoncé structure la réponse en deux tirets : y répondre dans
l'ordre, avec un titre pour chacun, est la moitié du travail. Le piège est de répondre en termes vagues
(« $A^{\ast}$ va plus vite parce qu'il sait où il va ») sans écrire les deux critères d'extraction `dist` $[u]$ et
`dist` $[u] + h(u)$, qui sont la réponse littérale à la première question posée. Point de vigilance qui
rapporte : caractériser les ensembles développés par une inégalité sur $f$, et mentionner les deux cas
limites $h \equiv 0$ et $h = \delta(\cdot,t)$ — cela prouve qu'on a compris que $h$ interpole entre « aucune information
» et « information parfaite ».

**Question 29**

**Stratégie.** Analyser $f(u) =$ `dist` $[u]+w h(u)$ comme une combinaison des deux termes, et raisonner
sur la comparaison de deux salles.

**Rédaction.** Écrivons la priorité pondérée sous la forme

$f(u) =$ `dist` $[u] + w h(u) = w \bigl(\frac{1}{w}$ `dist` $[u] + h(u)\bigr).$

Multiplier $h$ par $w > 1$ revient donc, à un facteur d'échelle global près (sans effet sur l'ordre), à
diviser par $w$ le poids du coût déjà parcouru. Autrement dit :
— le terme prospectif $h$ pèse $w$ fois plus que le terme rétrospectif `dist`;

— pour départager deux salles $u$ et $v$, il faut désormais un écart de coût déjà payé $w$ fois plus grand
pour compenser un même écart d'estimation restante : $f(u) < f(v) \Leftarrow\Rightarrow$ `dist` $[u] -$ `dist` $[v] <$
$w (h(v) - h(u))$.
Effet sur l'ordre d'exploration. L'algorithme devient plus « glouton » : il privilégie les salles proches
de la destination au sens de l'estimation, même si le chemin déjà emprunté pour les atteindre est
coûteux. La zone explorée se resserre le long d'une direction allant de $s$ vers $t$ (figure de la question
2gd8leo)uc.etLoqensun'deeelplueuxraec,dagéspuleiimdnésietée.psaérclleaisreeunlt $h$ le(pbeasrta-mfirèsttrese:ar $w$ ch $=$), $1$ qureidpolnonngee $Ad^{\ast}$ r;oi $w$ t v $\rightarrow$ ers $+t\infty$ sadnosnpnluesutneenirrecchoemrcpht $\square$ ee

**Commentaire du correcteur.** La réécriture $f = w ($ `dist`$/w+h)$ est le petit geste qui transforme
une réponse vague en une réponse démonstrative : elle montre que pondérer $h$ ou dévaluer `dist` est la
même chose. Le piège est de croire que multiplier $h$ par $w$ « accélère » l'algorithme au sens où chaque

opération serait plus rapide : ce n'est pas le cas, chaque opération coûte pareil, c'est le nombre de
ssaitluleesladévvaerlioapnptéeeesnqtruei ddeimuxinauleg.orPitohinmtedsecovnigniulas,nccee q: uciitvearultesmdieeuuxx qcua'sulnimloitnegs p $w$ ar $=$ agr $1$ apehte $w$. $\rightarrow +\infty$

**Question 30**

**Stratégie.** La question demande une réponse tranchée et une justification brève : le contre-exemple
minimal est la voie la plus courte et la plus sûre.

**Rédaction. Non**, on ne peut pas l'affirmer : en général $h_{w} = w h$ n'est plus admissible dès que
$w > 1$.
Contre-exemple. Considérons deux salles $s$ et $t$ reliées par un unique passage de coût 10, et
l'heuristique exacte $h(s) = \delta(s,t) = 10$, $h(t) = 0$, qui est bien admissible. Avec $w = 2$ :

$h_{w}(s) = 2 \times 10 = 20 > 10 = \delta(s,t),$

donc $h_{w}$ viole la définition de l'admissibilité en $s$.
Condition exacte. $h_{w}$ est admissible si et seulement si $w h(u) \leq \delta(u,t)$ pour toute salle $u$, c'està-dire
$h(u) \leq \frac{\delta(u,t)}{w}$ pour toute salle $u,$

condition strictement plus forte que l'admissibilité de $h$ dès que $w > 1$ et que $h$ n'est pas identiquement nulle. Elle signifie que $h$ sous-estimait déjà d'un facteur au moins $w$ : une heuristique de bonne
qualité (proche de $\delta$) est exactement celle qui perd le plus vite son admissibilité par pondération. $\square$

**Commentaire du correcteur.** Le piège serait de répondre « oui, car $h$ était admissible et on
ne fait que la multiplier » : la conservation d'une inégalité par multiplication par $w > 1$ ne vaut
que du côté de la minoration, or l'admissibilité est une majoration de $h$. Second piège, plus subtil :
répondre « non » sans contre-exemple. L'énoncé dit « justifier brièvement »; un contre-exemple à
deux sommets est la justification la plus brève qui soit, et elle est irréfutable. Point de vigilance :
la remarque finale — plus $h$ est informée, plus vite la pondération la rend inadmissible — n'est pas
demandée mais éclaire toute la sous-partie 3.1, et prépare la question 33.

**Question 31**

**Stratégie.** Deux tirets, deux réponses, en distinguant soigneusement ce qui est une tendance (le
nombre de salles explorées) de ce qui est un théorème (la garantie de qualité, démontrée à la question
33).

**Rédaction.** Nombre de salles explorées. Il diminue en règle générale quand $w$ croît. Le mécanisme
est celui de la question 29 : la priorité étant de plus en plus dominée par $h$, la recherche se concentre
le long d'un « couloir » orienté vers $t$ et développe de moins en moins de salles latérales. À la limite
$w$ les $\rightarrow$ sa $+$ lle $\infty$ s ,dl''uanlgourniitqhumeecdheevmieinn.t Cuneend'eesstcecnetpeegnldoaunttonpnaes quunieneprdoépvreiélotpépme,odnaontosnlee gcaasrafnatvioera:bsluer, qduees

graphes particuliers, augmenter $w$ peut engager la recherche dans un cul-de-sac dont il faut ensuite
ressortir, et donc augmenter le nombre de développements. Il faut dire « en pratique » ou « en règle
générale », pas « toujours ».
Qualité du chemin trouvé. Le chemin **n'est plus optimal en général**. En effet $h_{w} = w h$ n'est
plus admissible (question 30), donc l'argument de la question 24 ne s'applique plus et rien ne garantit
**dist** $[t] = \delta(s,t)$ à l'extraction de $t$. Mais la dégradation est bornée : on démontre à la question 33

que le chemin retourné est $w$-optimal, c'est-à-dire de coût au plus $w \delta(s,t)$. Le paramètre $w$ est donc
littéralement le facteur de dégradation garanti.
Résumé. $w$ est un curseur explicite entre deux ressources : plus $w$ est grand, moins on développe
de salles (gain de temps et de mémoire), et plus le chemin peut être long, mais jamais plus de $w$ fois
l'optimum. $\square$

**Commentaire du correcteur.** La faute que je crains le plus est l'affirmation péremptoire « le
nombre de salles explorées diminue toujours ». Ce n'est pas un théorème, et l'écrire comme tel est une
epfasluuttsleaodpbetoinmringaeuler»uép:ro;ilnlf'séaecu.rtiSrayejmocuoémtterimrqqueueumenleeanttpe,ensrdutearnelcesets,beeconornnddéoentpniraaernt,tleillefanmcetéescuuarffin $w$ itsm,psaeasnedsteqleudoicraieso«nlimlmeiatcenhqe $w$ ume $\rightarrow$ inlen $+$ s'e $\infty$ ensts,

de toute la sous-partie — et cela prépare exactement la question 33. Point de vigilance : justifier la
perte d'optimalité en renvoyant à la question 30, pas en la postulant.

**Question 32**

**Stratégie.** Question de synthèse : il faut relier les contraintes matérielles établies dans la partie 2
(mémoire de 64 Ko, question 11) et les propriétés de $A^{\ast}$ pondéré (questions 29 à 31), puis ajouter
l'argument propre au domaine, à savoir ce qu'un joueur perçoit.

**Rédaction.** Quatre arguments, du plus technique au plus spécifique au jeu vidéo.
1. Le budget de temps est un budget par image. Un moteur affiche 30 à 60 images par seconde,
soit 16 à 33 millisecondes pour tout faire; la recherche de chemin de chaque entité n'en reçoit qu'une
fraction. Ce qui compte n'est pas le temps moyen mais le temps maximal : un pic de calcul se
voit immédiatement à l'écran sous forme de saccade. Réduire le nombre de salles développées, c'est
réduire ce pic.
2. Le budget de mémoire est minuscule. La question 11 a établi qu'un monde de 64 Ko ne contient
de l'ordre de $10^{3}$ salles; la file de priorité et les tableaux annexes doivent tenir dans ce qui reste.
Or le coût mémoire de $A^{\ast}$ est proportionnel au nombre de salles ouvertes : moins on en développe,
moins le tas grossit. Le paramètre $w$ agit donc simultanément sur les deux ressources rares.
3. La dégradation est bornée et paramétrable. C'est ce qui distingue $A^{\ast}$ pondéré d'une heuristique
bricolée : la question 33 garantit un chemin de coût au plus $w$ fois l'optimum. Le concepteur choisit
donc son compromis en connaissance de cause — $w = 1,2$ pour un ennemi qui doit paraître intelligent,
$w = 3$ pour une entité de décor — et peut même faire varier $w$ selon la charge courante.
4. L'optimalité exacte n'a pas de valeur perceptible. Un joueur ne compare pas le chemin suivi
par un personnage au plus court chemin : il perçoit un mouvement plausible et une réactivité. Un
chemin 20% plus long est invisible; une image manquée ne l'est pas. Autrement dit, la ressource
que le jeu doit vraiment optimiser n'est pas la longueur du chemin mais le temps de calcul, et $A^{\ast}$
pondéré est exactement l'algorithme qui échange la première contre la seconde à taux garanti. $\square$

**Commentaire du correcteur.** Question ouverte, donc dangereuse : on peut y passer vingt minutes pour rien. Le format qui me paraît juste est celui de quatre arguments courts et numérotés,
dont au moins deux chiffrés à partir du sujet lui-même — les 64 Ko de la question 11 et le facteur
$w$ de la question 33. Le piège est de rédiger une dissertation générale sur les jeux vidéo sans jamais
citer une question antérieure : l'énoncé dit pourtant « en vous appuyant sur les questions précédentes
». Point de vigilance : mentionner que le critère dur est le temps maximal par image, non le temps
moyen; c'est ce qui explique qu'on préfère un algorithme un peu moins bon mais prévisible.

**Question 33**

**Stratégie.** L'énoncé découpe lui-même la preuve en deux étapes, et c'est exactement la bonne décomposition. Première étape : reprendre le lemme du sommet frontière de la question 24 et l'appliquer
à la priorité pondérée $f(v) =$ `dist` $[v] + w h(v)$; la majoration se fait en deux temps, l'admissibilité
de $h$ puis $w \geq 1$. Seconde étape : traduire la condition d'arrêt en une inégalité sur $minf$. Il faut
aussi traiter le cas où la boucle se termine par épuisement de la file plutôt que par le `break` : sinon
la démonstration ne couvre pas toutes les exécutions.

**Rédaction.** Notons $\delta = \delta(s,t)$, $f(u) =$ `dist` $[u] + w h(u)$ avec $w > 1$ et $h$ admissible, et rappelons
que `dist` $[u]$ est toujours le coût d'un chemin effectif de $s$ à $u$, donc `dist` $[u] \geq \delta(s,u)$.

**Étape 1 : sur un chemin optimal, une priorité majorée par** $w \delta$**.**
Soit $P = (s = v_{0},v_{1},...,v_{k} = t)$ un chemin optimal, de coût $\delta$. Plaçons-nous à un instant
quelconque de l'exécution où la file de priorité contient encore au moins un sommet de $P$, et soit
$v_{i}$ celui d'indice minimal parmi eux. Le lemme du sommet frontière de la question 24 — dont la
démonstration n'utilise ni l'admissibilité ni la valeur du poids $w$, mais seulement le fait que les
sommets $v_{0},...,v_{i-1}$ ont vu leurs arcs sortants relâchés avec leur valeur courante de `dist` — donne

`dist` $[v_{i}] = \delta(s,v_{i}).$

On en déduit la majoration annoncée :

$f(v_{i}) = \delta(s,v_{i}) + w h(v_{i})$
$\leq \delta(s,v_{i}) + w \delta(v_{i},t)$ admissibilité : $h(v_{i}) \leq \delta(v_{i},t),$ et $w > 0$
$\leq w \bigl(\delta(s,v_{i}) + w \delta(v_{i},t\bigr))$ car $w > 1$ et $\delta(s,v_{i}) \geq 0$
$= w \delta(s,v_{i}) + \delta(v_{i},t) = w \delta(s,t) = w \delta,$

la dernière égalité venant de ce que $v_{i}$ est situé sur un chemin optimal de $s$ à $t$, de sorte que
$\delta(s,v_{i}) + \delta(v_{i},t) = \delta(s,t)$.
Donc : tant qu'un sommet de $P$ est présent dans la file de priorité, la priorité minimale de la
file vérifie
$um_{\in fi}in_{le}f(u) \leq f(v_{i}) \leq w \delta.$ ( $\dagger$)

**Étape 2 : la condition d'arrêt conclut.**
L'algorithme s'interrompt sur le `break` lorsque le sommet $u$ qui vient d'être dépilé — donc celui
de priorité minimale — vérifie $f(u) \geq$ `best`, c'est-à-dire

$m_{\cdot}inf(\cdot) \geq$ `best`$.$ ( $\ddagger$)

Deux cas se présentent au moment de cet arrêt.
Cas 1 : la file contient encore un sommet de $P$. Alors $(\dagger)$ et $(\ddagger)$ se composent :

`best` $\leq m_{\cdot}inf(\cdot) \leq w \delta.$

Cas 2 : la file ne contient plus aucun sommet de $P$. En particulier $t \in/$ file. Or $t$ n'est retiré de
la file qu'après y avoir été inséré, ce qui n'arrive qu'à la suite d'une relaxation ayant fixé `dist` $[t]$
à la valeur d'un chemin complet de $s$ à $t$; la variable `best` a donc été mise à jour au plus tard à
cet instant, et `best` $\leq$ `dist` $[t]$. Par ailleurs, le lemme du sommet frontière appliqué à l'instant qui
précède l'extraction de $t$ et l'argument de l'étape 1 donnent `dist` $[t] \leq \delta$ dès que tous les sommets
de $P$ ont quitté la file (une récurrence identique à celle du lemme, poursuivie jusqu'à $v_{k} = t$). D'où
`best` $\leq \delta \leq w \delta$.

Dans les deux cas, le chemin retourné est un chemin complet de $s$ à $t$, de coût `best`, et il vérifie

`best` $\leq w \cdot \delta(s,t)$

c'est-à-dire exactement la définition d'un chemin $w$-optimal. $\square$

**Remarque.** Il est essentiel que `best` soit le coût d'un chemin effectivement construit : la conclusion
serait vide si `best` désignait une borne abstraite. C'est ce que garantit l'énoncé (« la variable `best`
contient à tout instant le coût du meilleur chemin complet trouvé jusqu'à présent »). Notons aussi que
la démonstration n'utilise jamais la monotonie de $h$ : la $w$-optimalité ne demande que l'admissibilité,
ce qui est heureux puisque $w h$ n'est plus admissible (question 30).

$minf$ **best** $w \delta$
$f$

condition d'arrêt : **best** $\leq minf \leq w \delta$

$s v1 v_{i} vi+1 t$

déjà extraits $f(v_{i}) \leq w \delta$

**Figure 9** – Mécanique de la garantie $w$-optimale. Tant qu'un sommet $v_{i}$ du chemin optimal reste
dans la file, sa priorité $f(v_{i})$ ne dépasse pas $w \delta$, ce qui plafonne la priorité minimale de la file.
La condition d'arrêt `min f` $\geq$ `best` force alors `best` sous ce plafond : le chemin déjà trouvé est
$w$-optimal.

**Commentaire du correcteur.** Question la plus difficile du sujet, et je crois que la clé est de
ne pas repartir de zéro : le lemme du sommet frontière a déjà été établi à la question 24 et il
se réutilise ici sans modification, puisque sa preuve n'invoque ni l'admissibilité ni la pondération.
L'énoncé le suggère d'ailleurs en proposant le même découpage. Trois pièges. (i) La majoration
$\delta(s,v_{i})+w \delta(v_{i},t) \leq w (\delta(s,v_{i})+\delta(v_{i},t))$ demande $w \geq 1$ : c'est le seul endroit où l'hypothèse $w > 1$
sert, et l'oublier laisse la chaîne d'inégalités incomplète. (ii) Il faut utiliser l'additivité $\delta(s,v_{i}) +$
$\delta(v_{i},t) = \delta(s,t)$, qui n'est vraie que parce que $v_{i}$ est sur un chemin optimal — l'écrire pour un
sommet quelconque serait faux. (iii) Le cas où la file ne contient plus aucun sommet du chemin
optimal doit être mentionné, ne serait-ce qu'en deux lignes; sans lui, la preuve ne couvre qu'une
partie des exécutions. Point de vigilance : rappeler d'une phrase que `best` est un coût de chemin
réel, sans quoi la conclusion « `best` $\leq w \delta$ » ne dit rien sur un chemin.
## Partie 4 — Arbres BSP et dérécursivation

**Question 34**

**Stratégie.** La définition du parcours infixe donnée par l'énoncé se transcrit littéralement. Le seul
point de conception est le traitement du fils absent, codé par $-1$ : on peut soit tester avant d'appeler,
soit accepter $-1$ en argument et sortir immédiatement. La seconde solution est plus courte et rend
la fonction totale.

**Rédaction.**

`void infixe(int n) {`
```
if (n == -1) { return; } /* sous-arbre vide */
```

```
infixe(bsp[n].filsDevant); /* 1. sous-arbre "devant" */
visite(n); /* 2. le noeud lui-meme */
infixe(bsp[n].filsDerriere); /* 3. sous-arbre "derriere" */
}
```
Terminaison. On raisonne par récurrence sur la hauteur $H$ du sous-arbre enraciné en `n` (finie,
l'arbre étant fini). Si `n` vaut $-1$, l'appel termine immédiatement. Sinon, les deux appels récursifs
portent sur des sous-arbres de hauteur au plus $H - 1$, donc terminent par hypothèse de récurrence.

Correction. Le corps de la fonction est la transcription mot pour mot des trois étapes de la
définition du parcours infixe : sous-arbre devant, nœud, sous-arbre derrière.
Complexité. Chaque nœud donne lieu à un appel et à une visite, et chaque appel effectue un
travail constant hors récursion : le parcours est en $O(N)$ pour $N$ nœuds. La profondeur de la pile
d'appels est la hauteur $H$ de l'arbre — entre $log_{2} N$ pour un arbre complet et $N$ pour un arbre
filiforme : c'est précisément ce coût mémoire que la dérécursivation de la question 35 va rendre
explicite et contrôlable. $\square$

4
0
devant derrière
2 6
1 2

1 3 5 7
3 4 5 6

ordre de visite infixe : 3, 1, 4, 0, 5, 2, 6

**Figure 10** – Arbre BSP complet à 7 nœuds numérotés en largeur (comme le tableau de la partie
4.2). Les chiffres en gras donnent le rang de visite du parcours infixe : on descend d'abord aussi
loin que possible côté « devant », on visite, puis on bascule côté « derrière ». C'est cet ordre que la
version itérative de la question 35 doit reproduire.

**Commentaire du correcteur.** Question offerte, à condition de ne pas se tromper d'ordre : le
parcours infixe visite le nœud entre les deux sous-arbres, pas avant (préfixe) ni après (suffixe).
L'erreur que j'attends le plus, sur un sujet où l'arbre est codé par un tableau, est l'oubli de la
sentinelle $-1$ : sans le test, `bsp[-1]` est un accès hors tableau, donc un comportement indéterminé.
Point de vigilance : le sujet précise que l'arbre est accessible par une variable globale `bsp`; il ne faut
donc pas la passer en paramètre, sous peine de ne pas respecter la signature imposée. Ajouter deux
lignes sur la terminaison et sur la profondeur de pile $O(H)$ est un investissement rentable : c'est
exactement la motivation de la sous-partie suivante.

**Question 35**

**Stratégie.** Il faut lire le squelette comme une machine à deux phases, et identifier ce que la version
récursive fait à l'endroit précis des lignes L1 et L2. On y arrive lorsque : le nœud courant vient d'être
visité, il n'a pas de fils « derrière », et la pile n'est pas vide. Dans la version récursive, c'est exactement
le moment où l'appel `infixe(n)` se termine et où l'on revient chez le père — lequel a fini son sousarbre « devant » et doit donc être visité. Les deux lignes manquantes sont donc le dépilement du
père.

**Rédaction.** Les deux lignes à écrire sont :

```
/* L1 */ sommet--; /* on depile : le pere est en sommet-1 */
/* L2 */ n = pile[sommet]; /* on remonte au pere : devant fini */
```
Le code complet devient :

`void infixe(int n) {`
```
/* pile : tableau d'indices, sommet : taille courante */
```
`while (true) {`
```
while (bsp[n].filsDevant != -1) { /* descente cote "devant" */
pile[sommet] = n;
sommet++;
n = bsp[n].filsDevant;
}
```
`while (true) {`
`visite(n);`
```
if (bsp[n].filsDerriere != -1) { /* on bascule cote "derriere" */
n = bsp[n].filsDerriere;
break;
}
```
```
if (sommet == 0) { return; } /* plus rien a remonter : fini */
```
`sommet--; /* L1 */`
`n = pile[sommet]; /* L2 */`
`}`
`}`
`}`

Justification. La pile contient exactement les nœuds dont le sous-arbre « devant » est en cours de
traitement et qui n'ont pas encore été visités, du plus ancien au plus récent — c'est-à-dire le contenu
utile de la pile d'appels de la version récursive. Trois situations se présentent après la visite de `n` :
— `n` a un fils « derrière » : la version récursive appelle `infixe(bsp[n].filsDerriere)` ; ici on pose
`n` sur ce fils et l'on `break` pour repartir dans la phase de descente;

— `n` n'a pas de fils « derrière » et la pile est vide : `n` était le dernier nœud à visiter, on sort;

— `n` n'a pas de fils « derrière » et la pile est non vide : l'appel récursif se terminerait et rendrait la
main au père, qui vient donc d'achever son sous-arbre « devant » et doit être visité. C'est le cas
traité par L1 et L2 : on dépile le père et l'on reboucle sur `visite(n)`.
Trace de contrôle sur l'arbre de la question 34. On part de $n = 0$, `sommet` $= 0$.

étape pile (bas $\rightarrow$ haut) $n$ action
123 $\varnothing00,1$ 013 ddpeeasssccdeennettfieels:: eedmmevppaiinlleet 01:,, `v` $nn$ `is` $\leftarrow\leftarrow$ `it` $13$ `e(3)`

54 $00,1$ 31 p `vi` a `s` s `i` d `t` e `e` fi `(` l `1` s`)` d, efirlrsièdreer,rpièirlee n: o $n$ n $\leftarrow$ vid $4$ e, `b`: `r` L `e` 1 `a`– `k` L2, $n \leftarrow 1$

67 $0\varnothing$ 40 `vviissiittee((40))`,, pfialssddeerrfiièlsrede:r $n$ ri $\leftarrow$ ère $2$:,L `b` 1 `r`– `e` L `a` 2 `k`, $n \leftarrow 0$

89 $\varnothing2$ 25 d `vi` es `s` c `i` e `t` n `e` t `(` e `5`:`)` e,mLp1i–lLe22,, $nn\leftarrow\leftarrow25$

1101 $\varnothing\varnothing$ 26 `vviissiittee((26))`,, fiplisledveirdreiè:re `re`: `t` $n$ `u` $\leftarrow$ `rn` $6$, `break`

L'ordre de visite obtenu est $3,1,4,0,5,2,6$, identique à celui de la version récursive (figure de la
question 34). $\square$

**Remarque.** La pile explicite doit être dimensionnée à la hauteur maximale de l'arbre, non à son
nombre de nœuds : c'est tout le bénéfice mémoire de la dérécursivation dans le contexte du sujet.
Pour un arbre BSP complet à $N$ nœuds, cela fait $log_{2}(N +1)$ entiers, soit une poignée d'octets, alors
que la pile d'appels du système stocke en plus, à chaque niveau, l'adresse de retour et les registres
sauvegardés.

**Commentaire du correcteur.** Question courte mais fine. Le piège principal est l'ordre des deux
lignes : écrire `n = pile[sommet]` puis `sommet--` lit une case au-dessus du sommet de pile, c'est-àdire une valeur périmée ou indéterminée. La convention posée par l'énoncé — « le sommet de la
pile est en position `sommet-1` » — est là pour être utilisée : on décrémente d'abord. Second piège :
croire qu'il faut ré-empiler le père ou remettre `n` sur son fils « derrière » ici; non, la boucle interne
rebouclera sur `visite(n)`, et c'est ce rebouclage qui fait tout le travail. Point de vigilance : une trace
sur un arbre de sept nœuds ne coûte que quelques lignes et vaut démonstration; sur une question
de dérécursivation, c'est la façon la plus rapide de se convaincre — et de convaincre — que les deux
lignes sont les bonnes.

**Question 36**

r **S** e **t** s **r** t **a** e **t** d **é** e **gi** l **e** a**.** divOisniovneueutculindeielnonieunpiafror4m01e esunvro $\left[$ i $3$ e $0\left[00,,7$ `R` $0$ `A` $0$ `N` $\right]$ `D`, `_` q `M` u `A` i `X` c $\right]$ osmuprt $\left[$ e $0,740000-\right]$, $3$ e $0$ t $0$ l' $+$ on $1$ tr $=$ an $4$ s $0$ la $1$ tevadleeu3r0s.0.Le

**Rédaction.**

`int alea(void) {`
```
return 300 + rand() % 401; /* 401 valeurs equiprobables */
}
```
bUanbifleosr.mLiteé.nNomotbornesd $R$'an $=$ té `R` c `A` é `N` d `D` e `_` n `M` ts `AX` d $+$'un $1$ lreesntoem $r$ b $\in$ re $\left[$ d $0$ e$,4$ v $0$ a $0$ le $\right]$ uvrsauptos $\lfloor$ s $R$ ib$/$ l $4$ e $0$ s $1$ d $\rfloor$ eo `r` u `an` $\lceil$ `d` $R$ `(`$/$`)` $4$, $0$ s $1$ u $\rceil$ ppseolsoénes $r$ é;qlu'éipcarort-

relatif entre deux probabilités est donc majoré par $401/R$. L'énoncé assimilant `RAND_MAX` à $+\infty$, cet
écart est négligeable et la loi obtenue est uniforme. $\square$

**Remarque.** Si l'on refusait cette approximation, la méthode exacte est le rejet : on tire tant que
la valeur dépasse le plus grand multiple de 401 inférieur à $R$.

`int alea(void) {`
```
int limite = RAND_MAX - (RAND_MAX % 401); /* plus grand multiple de 401 */
int r;
do { r = rand(); } while (r >= limite); /* rejet des valeurs en trop */
return 300 + r % 401;
}
```
Cette version est rigoureusement uniforme et termine presque sûrement (la probabilité de rejet à
chaque tirage est inférieure à $401/R$, très petite).

ee **C** tt **o** ee **m** lxlce **m** lue **e** stt **n** la **t** ic **a** ib **ir** eox **e** rnp **d** eli **u** c7i0t **c** e0m **o**, **r** pe **r** no **e** tu **c** rt **t** te **e** an **u** nd **r** tu**.** deepmLaearnpldaièéfgeoer«meisuntlcalletuisodné».copSmaercpoltn'eédndopenosciénv.atlC:eu'le'réssnto:ln' `%` ecrér `4` ep `0` u `0` rrécpdir'sioenddquiucitee $\left[$ `R` c $3$ l `A` a $0$ `N` s $0$ `D` s$,$ i `_` $6$ q `M` $9$ u `A` $9$ e `X` $\right]$,

est « assimilable à $+\infty$ »; c'est une invitation à justifier l'uniformité en une phrase, pas à l'ignorer.

Point de vigilance : ne pas écrire `rand() % 401 + 300` sans parenthèses mentales — en C, `%` est
prioritaire sur `+`, donc l'expression est correcte, mais il faut le savoir. Mentionner la méthode de rejet
est un bonus qui ne coûte que trois lignes.

**Question 37**

**Stratégie.** Une allocation, une boucle, deux tirages par nœud. La direction est un bit, donc
`rand() % 2`; la proportion est fournie par `alea`, ce qui est manifestement la raison d'être de la
question 36.

**Rédaction.**

`coupe* repartition(int n) {`
`assert(n > 0);`
```
coupe* coupes = malloc(n * sizeof(coupe));
assert(coupes != NULL);
for (int i = 0; i < n; i++) {
coupes[i].dir = rand() % 2; /* 0 : verticale, 1 : horizontale */
coupes[i].proportion = alea(); /* entre 300 et 700 inclus */
}
return coupes;
}
```
Les nœuds sont remplis dans l'ordre du parcours en largeur de l'arbre BSP, conformément à la
convention de l'énoncé : la case 0 est la racine, les cases 1 et 2 ses deux fils, et plus généralement les
cases $2i + 1$ et $2i + 2$ sont les fils de la case $i$. Le tableau renvoyé est à la charge de l'appelant, qui
devra le libérer. Complexité $O(n)$ en temps et en mémoire. $\square$

**Commentaire du correcteur.** Question offerte : trois lignes utiles. Le seul piège est de réécrire
à la main le tirage de la proportion ( `300 + rand() % 401`) au lieu d'appeler `alea` : ce n'est pas
faux, mais c'est ignorer l'enchaînement voulu par l'énoncé, et cela double le risque d'erreur d'indice.
Point de vigilance : ne pas oublier `assert(coupes != NULL)`, sur un sujet qui recommande explicitement assert, et ne pas confondre sizeof(coupe) avec sizeof(coupe). Une phrase rappelant la
numérotation en largeur prépare la question 38 et ne coûte rien.

**Question 38**

**Stratégie.** Toute la question tient dans une observation d'indexation. Le tableau des coupes est
numéroté en largeur : les fils du nœud $i$ sont $2i + 1$ et $2i + 2$. Or l'énoncé demande les régions dans
l'ordre $A,A_{1},A_{2},A_{11},A_{12},A_{21},A_{22},...$, qui est le même ordre en largeur. Si l'on range la région
initiale en case 0, alors :

la coupe $i$ découpe la région $i$ en les régions $2i + 1$ et $2i + 2$.

Une seule boucle croissante sur $i$ suffit donc, sans récursion ni file : lorsqu'on traite $i$, la région $i$ a
déjà été écrite, puisque son père $\lfloor(i - 1)/2\rfloor$ est strictement plus petit que $i$. Le tableau à renvoyer
a $2n + 1$ cases ( $n$ régions découpées plus $n + 1$ régions finales), ce qui redonne bien 15 pour $n = 7$.

**Coquille de l'énoncé, et convention retenue.** L'énoncé emploie la lettre $n$ dans deux sens
différents : dans la signature `creation(int n)`, $n$ est le nombre de nœuds de l'arbre, tandis que
dans la phrase « la salle initiale occupe le carré de coordonnées $(0,0)$ et $(100n,100n)$, où $n = log_{2}(p)$

», $n$ désigne le nombre de niveaux de découpe. Les deux sont liés : un arbre binaire complet à $n$
nœuds a $n + 1$ feuilles, donc $p = n + 1$ salles finales et $log_{2}(p) = log_{2}(n + 1)$ niveaux. Je note
$k = log_{2}(n + 1)$ et prends pour côté du carré initial $100k$ ; pour $n = 7$ on retrouve $k = 3$ et un
carré $300 \times 300$. Comme `<math.h>` ne fait pas partie des en-têtes supposés inclus, $k$ est calculé par
doublements successifs.
Second point que l'énoncé n'écrit pas : lequel des deux fils est « devant », et depuis quel bord se
mesure la proportion. Le texte ne le dit nulle part, mais sa figure le dit : elle est accompagnée du tableau $(0,370),(1,690),(0,492),(0,405),(1,580),(1,465),(0,500)$, ce qui permet de lire la convention
sur les cinq coupes visibles. Les mesures relevées sur les troisième et quatrième dessins donnent :
— coupe 0 (verticale, 370) : $A_{1}$ occupe les $37\%$ de gauche — la proportion se mesure donc depuis
$x_{min}$ et $A_{1} =$ région $1$ est à gauche;

— coupe 1 (horizontale, 690) : $A_{11}$ est la bande **supérieure** et n'occupe que $31\% = 100\% - 69\%$
de la hauteur. La proportion se mesure donc depuis $y_{min}$ (le bas), mais la région $2i + 1$ est celle
du haut ;

— coupe 3 (verticale, 405) : le quatrième dessin porte un trait vertical dans la petite boîte en haut
à gauche, à $40\%$ de sa largeur — confirmant que $A_{11}$ est bien la bande supérieure;

— coupes 4 et 5 (horizontales, 580 et 465) : les traits horizontaux sont à $58\%$ et $46\%$ de la hauteur
comptée depuis le bas de leur région.
La convention retenue est donc, pour la région $i$ de coupe $($ `dir`$,$ `prop`$)$ :

`dir` $= 0 : x_{c} = x_{min} + \frac{prop}{1000}(x_{max} - x_{min}),$ région $2i+1 = [x_{min},x_{c}],$ région $2i+2 = [x_{c},x_{max}];$
`dir` $= 1 : y_{c} = y_{min} + \frac{prop}{1000}(y_{max} - y_{min}),$ région $2i+1 = [y_{c},y_{max}],$ région $2i+2 = [y_{min},y_{c}].$

Sur une copie, il est légitime d'annoncer explicitement la convention adoptée et de la justifier par la
figure : c'est ce qui est fait ici.

**Rédaction.**

`region* creation(int n) {`
`assert(n > 0);`
```
coupe* coupes = repartition(n);
region* regions = malloc((2 * n + 1) * sizeof(region));
assert(regions != NULL);
```
```
int k = 0; /* k tel que 2^k = n + 1 */
while ((1 << k) < n + 1) { k++; }
int cote = 100 * k;
```
```
regions[0].xmin = 0; regions[0].xmax = cote; /* region initiale */
regions[0].ymin = 0; regions[0].ymax = cote;
```
`for (int i = 0; i < n; i++) {`
```
region r = regions[i]; /* region decoupee par la coupe i */
region g = r, d = r; /* les deux moities */
if (coupes[i].dir == 0) { /* verticale : partage en x */
int xc = r.xmin + (r.xmax - r.xmin) * coupes[i].proportion / 1000;
g.xmax = xc;
d.xmin = xc;
} else { /* horizontale : partage en y */
int yc = r.ymin + (r.ymax - r.ymin) * coupes[i].proportion / 1000;
g.ymin = yc; /* 2i+1 : bande superieure */
```

```
d.ymax = yc; /* 2i+2 : bande inferieure */
}
regions[2 * i + 1] = g;
regions[2 * i + 2] = d;
}
free(coupes);
return regions;
}
```
Correction. L'invariant est : avant l'itération $i$, les régions d'indice $0$ à $2i$ sont toutes écrites. Il
est vrai pour $i = 0$ (la région 0 vient d'être posée), et l'itération $i$ lit `regions[i]` — licite car $i \leq 2i$
— puis écrit $2i + 1$ et $2i + 2$, ce qui le rétablit pour $i + 1$. En sortie, toutes les cases de $0$ à $2n$ sont
édceruitxest,absoleitaulexss $2$ u $n$ iv $+$ en $1$ trléagimonêms aennnuomncééreost.aLtiaoncoernrelsaprogneudra.nce nœud $\leftrightarrow$ région est valide parce que les

Complexité. $O(n)$ en temps, $O(n)$ en mémoire pour le résultat. Le tableau `coupes`, purement
interne, est libéré avant le retour; le tableau `regions` est à la charge de l'appelant.
Réserve de périmètre. Les affectations `region g = r, d = r;` et `regions[2*i+1] = g;` copient
une structure entière. C'est du C parfaitement standard, mais l'annexe A du programme ne mentionne explicitement que l'accès champ par champ. Pour s'en tenir strictement à cette liste, on
développe ces copies en quatre affectations ( `g.xmin = r.xmin;` etc.) : le code est plus long, le résultat rigoureusement identique — les deux versions ont été compilées et exécutées, et rendent les
mêmes 15 régions sur l'exemple de l'énoncé.
Vérification numérique sur l'exemple de l'énoncé ( $n = 7$, $k = 3$, côté 300, coupes
$(0,370),(1,690),(0,492),...$) :

$\frac{i région découpée coupe régions produites}{0 A = [0,300] \times [0,300] verticale à x = 111 A_{1} = [0,111] \times [0,300], A_{2} = [111,300] \times [0,300]}$

12 $AA_{2}^{1}$ hveorrtizicoanlteaàle $x$ à $=y 2=03207 AA_{21}^{11} == \left[01,1111,12]03\times] [\times20[70,,330000\right]$,, $AA_{22}^{12} == \left[02,0131,13]00\times] \times[0,[200,73]00]$

Deux contrôles sur la figure de l'énoncé. Les sous-salles $A_{21}$ et $A_{22}$ sont de largeurs voisines (92 et
97), la proportion 492 étant proche de la moitié : c'est bien ce que montre le troisième dessin. Et $A_{11}$,
bande supérieure de hauteur $300 - 207 = 93$, occupe $31\%$ de la hauteur de $A_{1}$ : c'est exactement la
proportion mesurée sur ce même dessin, où $A_{11}$ est nettement plus petite que $A_{12}$. $\square$

coupe 0 (verticale, 370 pour mille)

$A111 A112$
$A211$

$A^{121} A A$
$221 222$

$70$
$2$
$A_{122} A^{212}$

$111 = 300 \times 370/1000$

**Figure 11** – Partition engendrée par l'arbre BSP de l'exemple, avec le carré initial $300 \times 300$
( $k = log_{2} 8 = 3$). Traits épais : les coupes 0 à 2 (niveaux 0 et 1); pointillés : les coupes 3 à 6 (niveau
2). Les huit régions finales sont les feuilles; avec les sept régions découpées, le tableau renvoyé en
compte $2 \times 7 + 1 = 15$. Ce pavage est celui du dernier dessin de l'énoncé : bande $A_{11}$ étroite en
haut à gauche, coupée verticalement à $40,5\%$; bande $A_{12}$ large en dessous, coupée horizontalement
à $58\%$ de sa hauteur comptée depuis le bas; trait horizontal à mi-hauteur ( $46,5\%$) dans $A_{21}$ et trait
vertical médian dans $A_{22}$.

**nœuds internes** 0
(les coupes) $r_{ég.}$ **1** $r_{ég.}$ **2**

1 2

**3 4 5 6**

3 4 5 6

**feuilles 7 8 9** $1_{0} 1_{1} 1_{2} 1_{3} 1_{4}$
(régions finales)

**Figure 12** – Correspondance entre les deux tableaux. Le nœud $i$ porte la coupe `coupes[i]` et
découpe la région `regions[i]` en les régions `regions[2i+1]` et `regions[2i+2]` (étiquettes portées
par les arêtes). Les sept coupes produisent huit régions finales (cases grisées, indices 7 à 14) : le
tableau renvoyé compte bien 15 régions.

**Remarque** (Point de vigilance sur les arrondis)**.** Les divisions sont entières : $x_{c} = x_{min} + (x_{max} -$
$x_{min})\cdot p/1000$ tronque vers le bas. Avec un côté initial $100k$ et jusqu'à $k$ coupes empilées sur un même
axe, la plus petite dimension possible est de l'ordre de $100k \cdot (0,3)^{k}$, qui tend vers 0 quand $k$ croît :
au-delà d'une dizaine de niveaux, des régions de largeur nulle apparaissent. Le contexte du sujet
(quelques niveaux, cf. la figure de l'énoncé) exclut ce régime, mais une carte de jeu réelle imposerait
soit une taille minimale de région, soit un carré initial exponentiel en $k$ plutôt que linéaire.

**Commentaire du correcteur.** C'est la dernière question, la plus difficile de la partie 4, et je la
crois très rentable pour qui prend deux minutes de recul avant d'écrire. Le piège central est de partir
sur une récursion ou sur un parcours en largeur avec une file, en calquant le vocabulaire de l'énoncé
(« arbre BSP »). C'est possible, mais bien plus long que la boucle croissante : l'observation décisive
est que la numérotation en largeur des coupes et celle des régions coïncident, donc que la coupe

$i$ opère sur la région $i$ et produit les régions $2i + 1$ et $2i + 2$. Trois autres pièges. (i) La taille du
tableau : $2n + 1$ et non $n + 1$ (l'énoncé demande explicitement « y compris la région initiale et les
régions intermédiaires », et donne 15 pour $n = 7$ — c'est une vérification offerte, il faut s'en servir).
(ii) Le côté du carré, $100log_{2}(n + 1)$ et non $100n$ : la lettre $n$ de l'énoncé change de sens en cours
de route, il faut le signaler et trancher, et calculer le logarithme sans **<math.h>**. (iii) La proportion
est en pour mille : la division est par 1000, pas par 100.
(iv) Et surtout : **la convention géométrique se lit sur la figure, elle ne s'invente pas.**
C'est le piège le plus coûteux, parce qu'il est silencieux — le code « marche » et produit un pavage
plausible. La convention naturelle « la région $2i + 1$ est toujours celle des petites coordonnées » est
fausse ici : le troisième dessin de l'énoncé montre $A_{11}$ en haut de $A_{1}$ et occupant $31\%$ de sa hauteur,
alors que la coupe 1 porte la proportion $690$. Adopter la convention « bas » revient à échanger $A_{11}$ et
$A_{12}$ et produit, sur l'exemple de l'énoncé, un pavage symétrique du bon par rapport à l'horizontale.
Les valeurs $690$, $580$ et $465$ du tableau fourni permettent de trancher sans ambiguïté, à condition de
prendre la peine de mesurer sur le dessin plutôt que de supposer. Point de vigilance final : libérer le
tableau des coupes, purement interne, et le dire.
## Conclusion

Le sujet est d'une remarquable cohérence : la même question — combien coûte l'information?
— est posée quatre fois, dans quatre langages différents. Elle coûte des octets et des pointeurs quand
on compare les listes chaînées au format CSR (questions 10, 18, 19); elle coûte des développements
de sommets quand on compare Dijkstra, $A^{\ast}$ et sa version pondérée (questions 28 à 33); elle coûte
de la pile d'appels quand on dérécursive un parcours d'arbre (questions 34, 35); et elle se paie en
optimalité perdue, mais bornée, quand on accepte un chemin $w$-optimal.
Trois résultats méritent d'être retenus au-delà de l'épreuve :
— le format CSR rend le degré accessible en $O(1)$ et divise l'empreinte mémoire par environ $5/3$,
au prix de la rigidité de la structure;

— le lemme du sommet frontière (question 24) est l'outil unique qui démontre à la fois la correction
de Dijkstra, celle de $A^{\ast}$ admissible, la propriété de fermeture définitive sous monotonie et la
garantie $w$-optimale — quatre résultats pour une seule idée, à savoir regarder le premier sommet
d'un chemin optimal resté dans la file;

— la coïncidence des numérotations en largeur des coupes et des régions (question 38) transforme
un parcours d'arbre en une boucle **for** croissante.
Enfin, une mise en garde de méthode : le point le plus délicat du sujet n'est pas une question
difficile mais une question qui semble facile — la question 23, où changer l'initialisation de Dijkstra
oblige à changer aussi l'initialisation de la file de priorité, sous peine d'un algorithme silencieusement
faux. Les sujets d'informatique récompensent rarement la virtuosité; ils récompensent la relecture
d'un invariant.

Rappel : les blocs « Commentaire du correcteur » n'expriment aucune position officielle du concours. Ils relèvent de
la seule analyse du rédacteur, faite à partir de l'énoncé et du programme officiel de la filière MPI (millésime 2021),
et ne s'appuient sur aucune source d'autorité relative à la session 2026, aucune n'étant publiée à la date de rédaction.
