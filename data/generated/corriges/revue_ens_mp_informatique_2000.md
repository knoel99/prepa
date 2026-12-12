# ENS MP — Informatique 2000 · Revue

## Sources et couverture

Les deux corrigés ont été rédigés après lecture intégrale du texte et vérification des passages lacunaires sur le PDF local. La revue porte sur les 20 questions, numérotées de 1.1 à 1.5, de 2.1 à 2.5 et de 3.1 à 3.10, ainsi que sur les trois sous-questions de 1.2. [Texte extrait](../../../../sources/annales/ens_mp_informatique_2000/sujet.txt) · [PDF local](../../../../sources/annales/ens_mp_informatique_2000/sujet.pdf).

## Limites de l’extraction texte

| Passage | Défaut de l’extraction | Vérification effectuée |
|---|---|---|
| Q1.2 à Q1.4 | Les définitions de $W$, $U^{(k)}$ et $V^{(k)}$ sont en partie effacées. | Les formules et le signe du test diagonal ont été relus sur les pages 2 et 3 du PDF. |
| Figure 1 | L’extraction ne restitue pas les flèches du transducteur d’exemple. | La figure et les transitions décrites dans le texte concordent sur la page 5. |
| Q2.4 et Q3.8 | Le schéma de Q2.4 est absent du texte. Cette perte empêche de déterminer la transduction et de calculer les états normalisés à partir du texte seul. | La page 6 donne les six transitions, les états initiaux $1$ et $4$ et l’état final $1$. Ces données sont transcrites en tableau dans Q2.4 et utilisées pour les cinq états de Q3.8. |
| Q3.5 à Q3.9, figure 2 comprise | Plusieurs égalités de mots, les chemins synchronisés et des étiquettes de la figure de normalisation sont tronqués. | Les pages 7 à 10 ont permis de vérifier le jumelage, les hypothèses de Q3.5, les chemins de Q3.6 et la règle d’extraction du plus long préfixe commun. |

Le fac-similé local résout les lacunes de l’extraction qui affectent les réponses. Les données des figures employées dans les calculs sont restituées par les tables et les descriptions des deux corrigés.

## Points vérifiés à la relecture

| Questions | Point de correction |
|---|---|
| Q1.2 à Q1.5 | Les preuves distinguent la borne sur la longueur d’un circuit élémentaire, l’existence d’un chemin témoin et la majoration des poids après un balayage en place. La complexité de Q1.5 inclut l’initialisation et traite séparément le graphe sans arc. |
| Q2.1 à Q2.5 et Q3.4 | Les sorties initiales et finales, le mot vide et le domaine sont explicités. La construction quadratique compte les mots distincts. Les deux entrées choisies en Q3.4 sont admissibles pour des opérandes strictement positifs. |
| Q3.2 | Le test porte sur le produit accessible et traite séparément les maxima d’arcs parallèles pour les deux signes. La borne en $n$ est donnée à alphabet d’entrée fixé, avec indication du coût de construction et de lecture si ces données varient. |
| Q3.5 à Q3.7 | L’effacement retire deux boucles synchronisées et préserve la distance entre sorties. Dans la réciproque de Q3.7, la coaccessibilité fournit les suffixes fixes qui rendent les entrées pompées admissibles. |
| Q3.8 à Q3.10 | Le tableau conserve les résidus après émission de leur préfixe commun et tient compte des sorties finales. Le seuil de longueur et les conflits de sorties donnent un algorithme qui termine aussi sur les cas négatifs. La fonction partout indéfinie est traitée par son représentant dégénéré, avec un état initial et aucun état final, puisqu’une machine à état initial unique et émondée doit accepter au moins un mot. |

Les récurrences et la relaxation de la partie I ont été comparées à une énumération des circuits élémentaires sur 400 petits graphes. La table de la retenue de Q2.3 a été vérifiée sur 3 600 couples d’entiers positifs. Chaque transition de Q3.8 a été recalculée depuis la table de Q2.4, puis les deux machines ont été comparées sur les entrées de longueur 0 à 150. Ces contrôles complètent les preuves données dans les corrigés.

Les solutions coïncident dans les deux versions. Les en-têtes, la numérotation, les indications, les délimiteurs mathématiques et l’absence de caractères de contrôle parasites ont été vérifiés. Le guidé contient environ 1,63 fois autant de mots que le brut.
