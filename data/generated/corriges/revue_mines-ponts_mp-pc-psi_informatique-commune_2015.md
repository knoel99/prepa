# Revue du corrigé — Mines-Ponts MP-PC-PSI, informatique commune 2015

Les 23 questions sont traitées dans les deux versions. La source est le texte extrait fourni ; aucune copie antérieure ni aucun rapport de jury n’ont été fournis.

| Périmètre | Limite ou incertitude | Traitement retenu |
|---|---|---|
| Q2 | Le quantum d’une pleine échelle et l’écart entre valeurs d’un étalonnage imposant deux points extrêmes ne sont pas définis de la même manière. | Réponse principale en $10/1024$ volt ; convention alternative en $10/1023$ volt explicitement distinguée. |
| Q3 | Les bibliothèques de liaison série réelles n’ont pas toutes le contrat indiqué par le sujet. | Le code emploie exclusivement le contrat donné : lecture du nombre demandé de caractères sous forme de chaîne. |
| Q5, figure 1 | Les unités des axes sont lisibles, mais pas une série numérique permettant de reproduire la courbe expérimentale. | Fonction de tracé paramétrée par les mesures. Aucune ordonnée n’est inventée. Avec la conversion signée indiquée et sans décalage, le maximum positif serait $511\times0{,}004\,\mathrm A$, soit $2{,}044\,\mathrm A$ ; les graduations de la figure ne justifient pas de changer cette conversion. |
| Q12–Q13, Q17–Q21, annexe | `get2q` est absent des définitions. La construction littérale échoue dès le premier calcul du poids d’une feuille. | Erreur d’exécution signalée ; remplacement local par `get2`, seul accesseur défini qui renvoie le poids de la feuille. |
| Q18–Q19 | Un décompte de tests n’est pas un temps d’exécution complet ; `build_huffman_tree` reçoit un texte, et non la liste déjà formée. | Distinction entre conditions de `insert_item`, appels au comparateur et coûts des listes Python. Séparation de la longueur du texte et du nombre de symboles distincts. |
| Q20–Q21, figure 2 | Le dessin de la figure 2 n’est pas restitué. En outre, le parcours du dictionnaire ne départageait pas les poids égaux dans un ordre garanti par le langage en 2015. | La représentation de l’annexe suffit au dessin demandé. Un arbre est donné intégralement, avec la permutation décrivant l’autre résultat possible. |
| Q23 | Ni les 101 mesures ni la tolérance ne sont chiffrées. | Critère d’écart maximal proposé et décision programmée pour toute tolérance admissible ; aucun diagnostic expérimental inventé. |

**Questions non traitables faute de figure : aucune.** Les compteurs ci-dessous concernent le corrigé ; la coquille bloquante de l’annexe est une anomalie de la source.

erreurs_majeures: 0  
erreurs_mineures: 0  
questions_non_traitees_source: 0
