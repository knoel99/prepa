# ENS MPI — Informatique fondamentale 2024 · Revue du corrigé

## Périmètre et sources

La fiche `data/sources/annales/ens_mpi_informatique-fondamentale_2024/sujet.txt` a été lue intégralement. Elle identifie l’épreuve commune MP et MPI et contient ses références, sans le corps des questions. Le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2024.py` associe à cette épreuve le même document `24_mp_sujet_InfoFond.pdf`.

Le texte complet lu pour la rédaction est `data/sources/annales/ens_mp-mpi_informatique-fondamentale_2024/sujet.txt`. Le PDF du même dossier confirme la session, les filières et les éléments graphiques. Les pages citées ci-dessous suivent la pagination imprimée. Cette revue porte sur les deux nouvelles rédactions. Aucun rapport de jury n’a été utilisé.

| Partie du sujet | Repères dans les deux versions | Nombre de solutions |
| --- | --- | --- |
| I.1 à I.5 | Q1 à Q5 | 5 |
| II.1 à II.3 | Q6 à Q8 | 3 |
| III.1 à III.7 | Q9 à Q15 | 7 |
| IV.1 à IV.6 | Q16 à Q21 | 6 |
| V.1 à V.6 | Q22 à Q27 | 6 |
| VI.1 à VI.10 | Q28 à Q37 | 10 |

Les 37 questions sont traitées dans les deux versions. Le repère original figure en tête de chaque solution.

## Figures et limites de la transcription

| Repère | Risque | Vérification et traitement |
| --- | --- | --- |
| Q1, I.1, p. 3 | Majeur. Les lettres seules ne déterminent pas les arêtes. | Le PDF montre le triangle $bcd$ et l’arête $ab$. Les trois optima sont justifiés par des témoins et des bornes. |
| Q7 et Q8, p. 4 | Mineur. Les traits de l’arbre sont absents du texte. | Le tableau des voisins donne directement les arêtes. Le guide utilise ce tableau pour les deux traces. |
| Q11, III.3, p. 6 | La figure est à construire par le candidat. | Le dessin en caractères représente un seul exemplaire de chaque sommet. Les signes `+` indiquent les changements de direction des traits. Les classes ont les effectifs $4,2,1,1$. |
| Q28 et Q29, VI.1 et VI.2, p. 10 | Majeur. La transcription perd les segments, dont l’arête intérieure. | Le PDF confirme le contour $abcdea$ et l’arête $ce$. Cette dernière invalide le troisième vecteur. L’ordre et les fractions des quatre vecteurs ont été relus sur la même page. |
| Q34 à Q36, p. 11 | Majeur. Les barres de valeur absolue et de cardinal sont mal restituées. | Le PDF confirme la distance au seuil dans la définition du pas et le cardinal de la classe médiane au test de la ligne 4. |

Les deux graphes à lire ont ainsi pu être déterminés sans déduire leurs arêtes de la seule position des lettres. Aucune figure nécessaire à une réponse ne reste indéterminée.

## Points de fond contrôlés

- **Q2.** Le sujet définit le cycle à partir de deux sommets. À cet ordre, le graphe simple conserve son unique arête. Aucun cycle à un sommet n’est introduit.
- **Q7 et Q8.** Les temps linéaires reposent sur le parcours usuel des ensembles de voisins en temps proportionnel à leur taille, avec un coût fixe par liste. Les quatre opérations explicitement énumérées ne précisent pas ce coût. La file de Q7 recontrôle le degré après extraction et la récursion de Q8 distingue le parent des enfants.
- **Q11 et Q12.** Un ordre de choix autorisé suffit à minorer le pire cas. Le guide prouve en plus la borne supérieure de huit pour le dessin de Q11 en appariant chaque feuille à son voisin.
- **Q19, IV.4, p. 7.** Il existe une incompatibilité importante entre la représentation par matrice seule et le temps linéaire demandé. La preuve avec un chemin à trois sommets et des isolés garde le degré maximum exactement égal à deux sur les deux entrées. Le parcours linéaire sur listes et le coût quadratique d’accès à la matrice sont distingués. Le temps de Q21 inclut cet accès.
- **Q21.** Les budgets inférieurs à trois sont résolus à coût quadratique par IV.3. Une branche impossible compte au plus pour une feuille. La récurrence fournie borne les feuilles, puis le décompte des nœuds internes donne le coût global.
- **Q22 et Q25 à Q27.** La garantie de taille ne s’applique qu’aux instances positives. Un dépassement autorise donc le rejet. Q22 traite également le cas où la définition ne garantit aucun temps d’évaluation de la fonction de taille. Q25 maintient les degrés et utilise le budget courant. Q26 interprète les bornes de l’énoncé comme portant sur les cardinaux des deux ensembles.
- **Q33 à Q37.** La perturbation est contrôlée avant toute comparaison des coûts. Le pas nul est traité séparément. La preuve fournit un optimum entier compatible avec les choix fixés. La réduction polynomiale s’arrête avant la recherche exhaustive sur le noyau.

## Vérifications locales

Les contrôles de forme ont porté sur la succession des repères du sujet, les 37 rubriques de solution dans chaque fichier, les indications avant chaque solution du guide, les délimiteurs mathématiques et le rendu KaTeX. Le guide compte 54 indications et dépasse le double du brut en nombre de caractères.

Des transcriptions de contrôle en mémoire ont été comparées à l’énumération des couvertures.

- Les deux procédures sur les arbres donnent le minimum sur les 1 442 arbres étiquetés de un à six sommets.
- Sur les 1 100 graphes simples étiquetés de zéro à cinq sommets, les deux algorithmes récursifs et les réductions par degrés concordent avec la recherche exhaustive pour les 6 505 couples formés avec un budget de zéro au nombre de sommets.
- Sur le dessin de Q11, l’énumération des couvertures donne quatre et l’exploration de tous les choix de degré maximum donne huit au pire.
- Pour les mêmes petits graphes, une vérification complémentaire des échanges de la partie VI a utilisé des poids multiples d’un quart entre zéro et un. Les 11 268 couples testés associent un minimum sur cette grille à un optimum entier. Ce contrôle fini ne remplace pas la preuve pour les coordonnées réelles.
