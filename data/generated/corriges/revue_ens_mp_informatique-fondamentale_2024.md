# ENS MP — Informatique fondamentale 2024 · Revue du corrigé

## Source et périmètre

Le fichier demandé `data/sources/annales/ens_mp_informatique-fondamentale_2024/sujet.txt` a été lu intégralement. Il contient une notice qui désigne la composition commune aux filières MP et MPI. Le nom du PDF indiqué, `24_mp_sujet_InfoFond.pdf`, et sa provenance concordent avec le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2024.py`.

L’énoncé complet a donc été lu dans `data/sources/annales/ens_mp-mpi_informatique-fondamentale_2024/sujet.txt`. Le fichier `sujet.pdf` du même dossier confirme le titre *Couverture minimale d’un graphe*, les deux filières et la date du 19 avril 2024. Les numéros de pages ci-dessous suivent la pagination imprimée.

La relecture concerne les deux nouvelles versions MP. Elle s’appuie sur l’énoncé, avec une comparaison ponctuelle au corrigé commun MP-MPI déjà présent dans le dépôt. Aucune copie de candidat n’était fournie à évaluer. Aucune appréciation n’est attribuée au jury.

| Partie | Repères du sujet | Repères des deux corrigés |
| --- | --- | --- |
| I | I.1 à I.5 | Q1 à Q5 |
| II | II.1 à II.3 | Q6 à Q8 |
| III | III.1 à III.7 | Q9 à Q15 |
| IV | IV.1 à IV.6 | Q16 à Q21 |
| V | V.1 à V.6 | Q22 à Q27 |
| VI | VI.1 à VI.10 | Q28 à Q37 |

## Limites de l’extraction et corrections

| Repère | Gravité et constat | Traitement |
| --- | --- | --- |
| I.1, p. 3 | Majeure. Les lettres seules ne donnent aucune incidence certaine. | Le PDF montre le triangle $bcd$ et l’arête $ab$. Les quatre arêtes sont explicitées et les trois optima sont certifiés séparément. |
| II.2 et II.3, p. 4 | Précision de représentation. Les quatre opérations détaillées sur les ensembles ne précisent pas le coût d’une énumération. | Les deux versions explicitent le parcours des éléments de chaque voisinage. L’analyse linéaire compte les entrées ainsi parcourues. |
| III.3, p. 6 | Le dessin est demandé au candidat. | Une réalisation est construite à partir des trois conditions. Les sommets de la partie opposée aux quatre $a_i$ ont pour degrés successifs quatre fois 1, deux fois 2, une fois 3 et une fois 4. |
| IV.4, p. 7 | Majeure. La représentation matricielle imposée ne permet pas le temps linéaire demandé en général. | Le parcours linéaire avec voisinages disponibles est donné. Un chemin à trois sommets et des isolés prouvent la borne quadratique sur la matrice seule, même pour un degré maximum exactement égal à deux. IV.6 inclut cette lecture dans le coût de chaque appel. |
| V.5, p. 9 | Mineure. Les deux majorations portent typographiquement sur des ensembles. | On lit les cardinaux des ensembles de sommets et d’arêtes. Les deux majorations sont prouvées pour une instance réduite positive. |
| VI.1 et VI.2, p. 10 | Majeure. Les traits du graphe sont absents du texte. | Le PDF confirme le contour $abcdea$ et l’arête intérieure $ce$. Le tableau de VI.2 contrôle les six sommes dans l’ordre des contraintes, y compris les deux défauts du deuxième vecteur. |
| VI.7 et VI.9, p. 11 | Majeure. Le texte perd les barres de valeur absolue du pas et celles du cardinal de la classe médiane. | Le PDF confirme la distance absolue à $1/2$ pour le pas et le test sur le nombre de sommets de valeur $1/2$ à la ligne 4. |

Les deux figures indispensables ont pu être lues sur le PDF local. Aucune arête n’a été déduite de la seule disposition des lettres.

## Points de raisonnement vérifiés

- **I.2 et II.1.** Le graphe simple $C_2$ a une seule arête. L’échange à une feuille garantit l’existence d’un optimum particulier. Le cas d’une arête isolée montre pourquoi il ne faut pas l’imposer à tous les optima.
- **III.3 et III.4.** L’ordre décroissant des classes de la seconde part est autorisé à chaque choix. Pour le dessin proposé, l’argument des feuilles privées borne aussi le pire résultat par huit.
- **IV.6.** L’appel à IV.3 pour les budgets de zéro à deux permet de prendre les valeurs initiales de la suite donnée sans décalage. Un budget négatif conduit immédiatement à une feuille de rejet.
- **V.1.** Le texte révisé sépare le rejet d’une sortie trop grande et l’énumération sur une sortie qui passe ce test. Une preuve d’existence complémentaire évite toute hypothèse de calcul rapide de la fonction de taille.
- **V.4 à V.6.** Les degrés sont mis à jour après chaque suppression et comparés au budget révisé. La définition ne demande la borne sur la taille de sortie que pour les entrées positives.
- **VI.7 à VI.10.** L’admissibilité du vecteur perturbé précède la comparaison des coûts. Le cas du pas nul est traité sans division. La réduction renvoie le graphe induit par la classe médiane et le budget diminué de la taille de la classe haute. La recherche exhaustive ultérieure est distincte du calcul du noyau.

## Contrôles locaux

Les essais ont porté sur des transcriptions en mémoire des algorithmes. Ils complètent les preuves des deux versions.

- Sur les **1 442 arbres étiquetés de un à six sommets**, l’algorithme par feuilles renvoie une couverture minimum et la programmation dynamique donne sa taille pour chaque choix de racine.
- Sur les **1 099 graphes simples étiquetés de un à cinq sommets**, les deux décisions récursives et la réduction par les degrés concordent avec la recherche exhaustive pour **7 603 couples** formés d’un graphe et d’un budget, de $-1$ au nombre de sommets inclus.
- Sur le dessin de III.3, l’énumération des choix possibles à égalité donne les tailles 4, 5, 6, 7 et 8 pour Glouton. La couverture minimale vaut 4.
- Les 24 sommes d’extrémités du tableau de VI.2 ont été recalculées en fractions exactes. Pour VI.7 à VI.10, un contrôle sur les 75 graphes étiquetés de un à quatre sommets a comparé les optima entiers aux optima sur la grille des quarts. Les 1 246 couples testés respectent la faisabilité du vecteur perturbé et l’optimalité de la couverture transformée. Ce test discret ne remplace pas la preuve sur les réels.

Chaque version contient les **37 solutions dans l’ordre**, avec les quatre pseudo-codes demandés. Le guide comprend **60 indications** et mesure environ **2,07 fois** la longueur du brut en caractères. La lecture par KaTeX a réussi pour les 314 formules du brut et les 419 du guide. Aucune question ne reste sans réponse.
