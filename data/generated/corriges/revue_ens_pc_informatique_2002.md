# ENS PC — Informatique 2002 · Revue

## Source et couverture

Le fichier `data/sources/annales/ens_pc_informatique_2002/sujet.txt` a été lu intégralement. C’est une notice JSON qui identifie le sujet commun d’informatique MP-PC de 2002. Elle donne le nom du fac-similé, la durée, le thème et les groupes concernés. Elle ne contient aucune question.

Le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2002.py` associe la même source à l’épreuve commune. Les huit pages de `data/sources/annales/ens_mp-pc_informatique_2002/sujet.pdf` ont donc été lues sur place. La page de garde mentionne expressément la filière PC, groupe I, pour les ENS de Paris et de Lyon. Le problème s’intitule « Ordres pour la terminaison des programmes et suites de Goodstein ». Il est distinct de l’épreuve de mathématiques-informatique de la même session.

La notice PC ne restitue aucune figure. Dans le fac-similé commun, les dessins de la page 3, l’arbre de 83 et la figure 1 de la page 5 sont lisibles. Il n’y a donc aucune valeur graphique à estimer ni aucune instruction à reconstituer par conjecture.

Les deux versions traitent les **29 questions** dans l’ordre du cahier. La numérotation reprend à 1 dans chaque partie. La revue porte sur les réponses confrontées au sujet. Il n’y a pas de copie de candidat à noter ni de commentaire attribué au jury.

| Partie | Pages | Questions | Vérification principale |
| --- | --- | --- | --- |
| 1 | 2 à 4 | 1 à 2 | Sens de la comparaison stricte et ordre des insertions dans `R` |
| 2 | 4 à 6 | 1 à 8 | Décomposition intégrale, pile, coût, valeurs de Goodstein et arithmétique limitée aux chiffres |
| 3 | 6 et 7 | 1 à 9 | Descente sur tous les arbres, bonne fondation sur les arbres ordonnés et canonicité |
| 4 | 7 et 8 | 1 à 8 | Trois clauses de comparaison, successeur, minimalité et calculs (a), (b), (c) de la question 8 |
| 5 | 8 | 1 à 2 | Équivalence de (a) à (d), vérification des règles sur les mots et preuve pour le plongement |

## Points d’énoncé et corrections

| Repère | Portée | Traitement |
| --- | --- | --- |
| 2.1 à 2.8 et 3.8 à 3.9 | Domaine implicite | La définition de l’exposant maximal suppose une base entière $b\ge 2$ et un entier à décomposer strictement positif. Le zéro est traité avant tout appel à `dec1`. |
| 2.2 | Convention de notation | La base est un paramètre de l’exponentiation. La lecture où 0 doit être l’unique constante est aussi traitée, en précisant la convention du produit vide. |
| 2.3 | Renvoi mineur et spécification incomplète | La fonction `R` est définie en 1.2. Le seul découpage en une puissance et un reste ne détermine pas l’arbre. On impose le choix maximal défini page 4. |
| 2.4 | Lecture de l’algorithme | Le cadre initial contient un reste nul et une liste vide. Après son dépilement, la dernière affectation donne une liste à un seul arbre, y compris pour l’entrée nulle. |
| 5.1 | Ambiguïté sur « croissante » | Les indices d’extraction sont strictement croissants. Une extraction constante rendrait (d) vraie pour n’importe quel ordre. Les valeurs extraites, elles, peuvent se répéter. |
| 5.2 | Irréflexivité | La première règle doit porter sur un mot non vide à gauche. Appliquée au mot vide, elle contredit la définition d’un ordre strict. |
| 5.2 | Lacune majeure | Le signe entre les suffixes dans la deuxième règle est strict. La règle n’assure donc pas la comparaison de deux mots dont seules les premières lettres diffèrent. |

Les deux versions distinguent le texte imprimé de la correction proposée en 5.2. Sur l’alphabet des entiers naturels, la comparaison par longueur puis par dernière lettre satisfait les règles après restriction de la première aux mots non vides. Les mots de deux lettres $i\,0$ y forment une antichaîne infinie. Ils sont donc aussi incomparables dans le plus petit ordre engendré par ces règles. Ce contre-exemple empêche de conclure à l’équivalence telle quelle.

L’ajout du cas de premières lettres strictement comparées à suffixes égaux permet de retrouver l’ordre de plongement. La démonstration donnée pour cet ordre conserve le préfixe de la mauvaise suite jusqu’au premier indice extrait et traite les trois positions possibles d’une bonne paire.

## Contrôles de fond

- **2.4 et 2.5.** Le variant compte deux fois les nœuds internes restant à développer, puis ajoute la hauteur de pile. Chaque tour le fait diminuer d’une unité. Le coût de l’évaluation récursive repose sur le modèle de calcul à coût constant indiqué dans le sujet.
- **2.6.** Les rangs 2 à 5 donnent successivement 10, 83, 1025 et 15625. La stricte croissance du changement de base donne l’unicité de l’antécédent de 84. L’écart à $k^k$ vaut 12500 au rang 5 et perd au plus une unité par étape. Il reste donc au moins 11505 au rang 1000.
- **2.7 et 2.8.** La seule addition sur des entiers dans la version limitée incrémente le nombre d’occurrences déjà présentes dans un bloc. L’exposant de la retenue est calculé sur son arbre. La valeur du premier argument des appels récursifs sert de mesure dans la preuve.
- **3.4 et 3.6.** Le choix d’une première lettre minimale ne suppose pas l’alphabet totalement ordonné. L’induction structurelle en 3.6 porte sur une borne quelconque. L’image dans les mots décroissants peut être une partie stricte de cet ensemble.
- **3.9.** On justifie que l’ancien arbre reste canonique dans la nouvelle base avant de comparer deux entiers écrits dans cette même base.
- **4.1 à 4.5.** La transitivité est établie sans utiliser la bonne fondation recherchée. Dans l’exclusion de la clause 3, la suite modifiée saute le terme suivant afin de couvrir aussi le cas d’égalité.
- **4.8.** La preuve met en correspondance des segments initiaux, en tenant compte du groupe supérieur nécessairement non vide quand son indice est positif. Le passage aux bornes supérieures traite le troisième argument. La seule croissance de l’inclusion de 4.6 ne déterminerait pas ces images.

## Vérifications locales

Des essais en mémoire ont confronté les algorithmes aux définitions, sans produire de fichier de test.

| Objet | Domaine exploré | Résultat |
| --- | --- | --- |
| Figure 1 et `erbra` | 4 207 entrées, bases 2 à 8 et entiers de 0 à 600 | Arbre, liste finale, diminution du variant à chaque tour, nombre de tours et valeur conformes |
| Changement de base | 3 862 entrées du même ensemble dont la nouvelle valeur est un entier exactement représentable dans la plage de calcul retenue | Arbre inchangé après redécomposition |
| Addition et multiplication | 17 500 triplets de base et d’opérandes, bases 2 à 8, chaque opérande de 0 à 49 | Les deux résultats coïncident structurellement avec les arbres des entiers attendus |
| Second ordre | Les 4 225 couples des 65 arbres d’au plus cinq nœuds internes | Comparaisons cohérentes avec un ordre total, domination des fils, absence de terme intermédiaire testé pour le successeur et accord sur les arbres ordonnés |
| Correspondance de 4.8 | 498 mots de longueur au plus 4 sur les quatre premiers alphabets finis considérés, mot vide compris à chaque rang | Images ordonnées, situées dans le bon segment et strictement croissantes |

Ces essais complètent les démonstrations. Les calculs du rang 1000 et des bornes supérieures reposent sur les preuves générales.

Chaque version contient 29 titres de question et 29 solutions. Le guide comporte 61 indications graduées, au moins une avant chaque solution, et un rappel de cours par partie. Son volume représente environ 1,89 fois celui du brut en caractères. Les formules des deux versions ont été analysées avec KaTeX en mode strict. Les blocs mathématiques portent chacun une seule relation. Les trois fichiers sont en UTF-8.
