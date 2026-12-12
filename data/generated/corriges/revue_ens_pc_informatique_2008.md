# ENS PC — Informatique 2008 · Revue du corrigé

## Identification de l'épreuve

Le fichier `data/sources/annales/ens_pc_informatique_2008/sujet.txt`, lu en entier, contient une fiche de provenance. Elle identifie le cahier commun aux filières MP et PC. La couverture du fichier local `data/sources/annales/ens_mp-pc_informatique_2008/sujet.pdf` confirme la session 2008, l'informatique, la durée de quatre heures et la mention PC, groupe I, pour les ENS de Paris et Lyon. Cachan figure uniquement sous la mention MP.

Le PDF commun a été lu intégralement. Les pages 1 à 7 sont imprimées et la page 8 est blanche. Le texte extrait du dossier commun ne contient que des sauts de page. Les définitions, les questions et l'encadré de `BaseMinimale1` sont lisibles sur les pages numérisées. Aucune donnée graphique ne manque. En Q2.4.1, les deux dessins sont demandés au candidat et se déduisent des listes d'arêtes de la page 5.

## Couverture et relecture

Il s'agit d'une rédaction pour la filière PC à partir du cahier commun. Le corrigé brut MP-PC du dépôt a servi à confronter les résultats. Les deux versions PC suivent les huit questions officielles, avec leurs 33 subdivisions terminales. Aucune n'est laissée en suspens.

| Question | Réponses | Points contrôlés |
| --- | ---: | --- |
| Q1.1 | 4 | Finitude, conservation de la connexité, existence d'une feuille, arrêt anticipé du comptage. |
| Q1.2 | 2 | Les quatre arêtes de la chaîne choisie figurent dans le sujet. Chaque arête de découverte est inscrite dans les deux listes. |
| Q1.3 | 5 | Unicité de la chaîne, longueurs dans le graphe complet, remontée jusqu'à l'ancêtre actif, coût proportionnel à la sortie en plus du parcours. |
| Q2.1 | 4 | Différence symétrique, parité de l'intersection, coordonnées sur les cordes, décomposition en cycles disjoints en arêtes. |
| Q2.2 | 2 | Indépendance et échange dans une base minimale. L'élément retiré intervient dans le développement du nouveau cycle et a un produit 1 avec le support. |
| Q2.3 | 4 | Le système tronqué dispose d'au moins une variable libre. Les mises à jour préservent la liberté. Les coûts excluent la recherche des cycles. |
| Q2.4 | 6 | Deux triangles dans le graphe initial, dix sommets et douze arêtes de poids nul dans le graphe signé. Projection par parité puis relèvement d'un cycle élémentaire pour le sens réciproque. |
| Q2.5 | 6 | Dimensions des blocs, inversion triangulaire, orientation de la matrice des produits, dernier bit non nul des supports et ordre des appels récursifs. |

## Points de vigilance et corrections

- **Q1.1.3 et Q1.3.3.** Les variantes retenues changent les opérations à compter. `SansCycleElem` s'arrête au premier dépassement de $2(n-1)$ entrées, d'où le coût $\Theta(n)$ dans le pire cas. `Phi` utilise les appels actifs d'un parcours en profondeur. La remontée exclut le père et fixe une seule orientation par corde. Le terme constant couvre le graphe réduit à un sommet.
- **Q2.3.1.** La liberté d'une variable est garantie dès que l'on conserve les $i$ premières cordes pour les $i-1$ équations. Les coordonnées restantes sont mises à zéro dans le vecteur de sortie de longueur $m$. Cette variante de Gauss donne le coût $O(m+i^3)$ par appel.
- **Q2.3.2.** La relecture a fait préciser que les additions s'inversent en réutilisant les coefficients calculés avant la transformation. Des produits recalculés après la mise à jour seraient nuls.
- **Q2.4.** Une chaîne projetée peut emprunter une même arête plusieurs fois. Le calcul des parités accepte les aller-retours et les poids nuls. La borne de coût de `PlusCourteChaine` tient compte de l'écriture du tableau renvoyé.
- **Q2.5.** Le bloc des lignes pertinentes de la matrice des supports est triangulaire supérieur. La matrice du système à résoudre est triangulaire inférieure. La relecture a distingué ces deux propriétés et explicité le rôle de l'hypothèse $N=2^\nu$. La sommation des coûts reste valable pour $\omega=2$.

## Vérifications indépendantes

Des transcriptions en mémoire des algorithmes ont été confrontées à des énumérations sur les 772 graphes simples connexes étiquetés ayant de un à cinq sommets. Le contrôle de `Phi` a porté sur 1 259 cycles fondamentaux. Chaque cycle est élémentaire et contient exactement une corde, rencontrée pour la première fois dans la sortie.

Sur les 626 graphes possédant au moins un cycle, deux pondérations ont été utilisées, l'une uniforme et l'autre à valeurs entières de 0 à 3. Pour les 5 532 couples de pondération et de support testés, le minimum des distances entre copies coïncide avec celui obtenu en énumérant les sous-graphes à degrés pairs admissibles. Le poids de la base a également été comparé à l'énumération exhaustive des bases dans les 1 230 cas de dimension au plus quatre. Les mises à jour successives et par blocs concordent dans les 988 cas où la dimension est une puissance de deux, à départage identique des ex æquo.

Ces vérifications portent sur les résultats des algorithmes. Les bornes asymptotiques utilisent les coûts de `PlusCourteChaine` et de `MulMat` donnés par le sujet.

## Contrôle éditorial

Les deux fichiers portent l'en-tête demandé, les deux titres de partie, la présentation, le bilan et huit rubriques `Solution`. Le guidé propose 23 indications avant les solutions et des rappels de cours. Sa longueur en caractères est d'environ 2,14 fois celle du brut. Les deux dessins sont intégrés en texte. Les blocs mathématiques sont appariés, avec une seule relation principale par ligne. Aucune figure illisible ni erreur de fond non résolue n'a été relevée.
