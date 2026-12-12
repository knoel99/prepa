# ENS MP — Informatique 2008 · Revue du corrigé

## Source et périmètre

Le fichier `data/sources/annales/ens_mp_informatique_2008/sujet.txt` a été lu en entier. Il contient une notice de provenance et un lien source. Le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2008.py` associe exactement ce lien au cahier commun d’informatique MP-PC.

L’énoncé a été lu sur les huit pages du fichier `data/sources/annales/ens_mp-pc_informatique_2008/sujet.pdf`. La couverture porte le code 80.04M, la session 2008, la mention MP groupe I et une durée de quatre heures. Le cahier compte sept pages imprimées et une dernière page blanche. Le texte, les indices et l’encadré de `BaseMinimale1` sont lisibles sur le fac-similé.

La rédaction part de l’énoncé. La revue porte sur les deux versions produites ici. Aucune erreur n’est imputée à une copie candidate ou à un rapport de jury. Les deux dessins de Q2.4.1 ont été construits à partir des six arêtes et du support donnés page 5. **Aucune réponse ne reste conditionnée à une figure illisible.**

## Couverture des questions

Les deux corrigés suivent les huit questions composites et traitent les mêmes **33 sous-questions**. Les numéros et lettres internes sont conservés dans chaque solution.

- **Partie 1** — Q1.1 comporte quatre réponses, Q1.2 deux et Q1.3 cinq.
- **Partie 2** — Q2.1 comporte quatre réponses, Q2.2 deux, Q2.3 quatre, Q2.4 six et Q2.5 six.

## Relecture de fond

**Q1.1 et Q1.2 — Connexité et parcours.** Le critère fondé sur le nombre d’arêtes utilise l’hypothèse de connexité de la page 3. L’arrêt anticipé de `SansCycleElem` justifie le coût linéaire en nombre de sommets même pour un graphe dense. L’étoile choisie pour l’exemple est centrée en 3. Le parcours général peut partir de 1 et produire un autre arbre valable.

**Q1.3 — Longueurs et énumération.** La majoration du nombre de cycles n’exige aucune identification des deux sens de parcours. Pour chaque corde, `Phi` fixe un seul sens par la relation d’ascendance du parcours en profondeur. Le coût inclut les listes produites et reste constant pour le graphe réduit à un sommet. Dans le graphe complet, la somme pour le chemin exclut les paires à distance un.

**Q2.1 et Q2.2 — Base et échange.** Les vecteurs sont additionnés modulo deux et les poids dans les réels. La décomposition à degrés pairs retire des cycles disjoints en arêtes, qui peuvent partager un sommet. Pour l’échange, le même vecteur de la base optimale a un coefficient non nul dans la décomposition du nouveau cycle et un produit non nul avec le support. Les cycles déjà choisis restent dans la base.

**Q2.3 — Calcul des supports.** La première méthode se restreint volontairement aux premières cordes en nombre égal au rang de l’itération. Il reste au moins une variable libre puisque le nombre d’équations est inférieur d’une unité. La seconde méthode conserve une famille libre par des additions de colonnes réversibles suivies du retrait du pivot. Les coûts des deux méthodes excluent ici les recherches de cycles, conformément à la consigne.

**Q2.4 — Poids nuls et parité.** Dans le graphe signé de l’exemple, les quatre branches entre les deux copies du sommet 1 totalisent douze arêtes. La projection bascule le bit de chaque arête à chaque passage. Une chaîne de poids minimal peut répéter des arêtes de poids nul. La justification du coût utilise la taille du tableau explicite rendu par `PlusCourteChaine`. Pour l’inégalité réciproque, on relève un cycle élémentaire de produit impair depuis l’un de ses propres sommets, ce qui justifie le minimum sur tous les sommets.

**Q2.5 — Calcul matriciel et récursion.** Les cycles indexent les lignes de la matrice des produits scalaires, les supports ses colonnes. La matrice du système est donc triangulaire inférieure à diagonale unité. L’inversion utilise deux appels récursifs de taille moitié. Les supports fournis à `MiseAJour` sont ceux obtenus à la fin du traitement de gauche. Le dernier 1 de chaque colonne de droite est préservé. Pour l’exposant 2, le coût des mises à jour comporte un facteur logarithmique, absorbé dans la borne demandée. Le cas d’une seule corde se réduit à une feuille.

## Vérifications locales

Les essais suivants ont porté sur des transcriptions en mémoire des algorithmes. Ils complètent les preuves des deux corrigés.

- Sur les 772 graphes simples connexes étiquetés d’un à cinq sommets, les parcours ont donné les nombres attendus d’arêtes d’arbre et de cycles fondamentaux. Les 1 259 cycles obtenus ont été vérifiés pour la fermeture, l’absence de répétition intérieure, l’appartenance des arêtes et l’unicité de la corde. Les formules du chemin et de l’étoile ont aussi été comparées à un décompte par paires jusqu’à 100 sommets.
- Les 626 graphes de cet ensemble possédant un cycle ont été traités avec deux jeux de poids, l’un entièrement nul, l’autre à valeurs entières entre 0 et 6. Pour les 5 532 choix de graphe, de pondération et de support, le minimum par projection coïncide avec celui obtenu en énumérant les ensembles d’arêtes à degrés pairs de produit impair.
- Le poids des bases a été comparé à celui d’une sélection indépendante par poids croissant parmi les vecteurs de degrés pairs. La version à mises à jour successives a été vérifiée sur les 1 252 cas pondérés. La version par blocs a été vérifiée sur les 988 cas où la dimension est une puissance de deux.
- La construction d’une solution non nulle a été vérifiée sur les 4 164 matrices binaires de formats $1\times 2$, $2\times 3$ et $3\times 4$. La formule d’inversion par blocs a été contrôlée par multiplication sur les 1 099 matrices triangulaires inférieures binaires inversibles d’ordres 1 à 5, avec complément par un bloc identité si nécessaire.

Aucun écart de résultat n’a été relevé sur ces essais.

## Relecture de forme

Deux défauts de présentation ont été corrigés. Les indices accentués ont été placés en mode texte pour le rendu mathématique strict. Les encadrés de méthode et de piège ont été placés après les réponses complètes pour que le repli de la solution ne masque aucune sous-question de manière partielle.

Les deux versions ont chacune huit titres de question et huit solutions. Le guidé propose 23 indications, des rappels de cours et des exemples. Sa taille en octets représente environ 2,22 fois celle du brut. Le rendu local reconnaît les huit solutions repliables du guidé. Les 265 formules du brut et les 425 du guidé passent le contrôle KaTeX strict. Les blocs mathématiques sont appariés, avec une seule relation principale par ligne. Les trois fichiers sont en UTF-8.
