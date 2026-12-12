# ENS MP — Informatique 2007 · Revue

## Source et périmètre

Lecture intégrale de `data/sources/annales/ens_mp_informatique_2007/sujet.txt`. Ce fichier contient une notice JSON de 678 octets, sans le corps des questions ni les figures. Le champ `lien_source` correspond exactement à l’entrée « ENS, MP-PC, Informatique, 2007 » de `src/bellecopie/corpus/banques_donnees/ens_informatique_2007.py`. Le même registre distingue l’épreuve de mathématiques-informatique.

Le scan local `data/sources/annales/ens_mp-pc_informatique_2007/sujet.pdf` a été lu en entier, garde et sept pages numérotées. La garde 70.04M confirme la session 2007, les groupes MPI et I de MP, les ENS de Paris, Lyon et Cachan, les quatre heures sans calculatrice et le partage du sujet avec le groupe I de PC pour Paris et Lyon. Les réponses reposent sur ce cahier. Les corrigés locaux de la fiche commune MP-PC ont servi de comparaison. Aucun rapport de jury n’a été utilisé.

Les deux versions suivent les repères imprimés du sujet **Graphes et jeux à deux joueurs**. Les numéros 2.1, 2.6 et 2.11 introduisent leurs sous-questions. La conclusion de 2.6 figure en Q2.6.2. La vérification de l’arène et de la condition de gain, demandée avant 2.8.1, est traitée séparément en Q2.8. On obtient **36 solutions** dans chaque version, dont dix dans la première partie. Aucune question n’est laissée sans réponse.

## Points de fond et corrections

**Q1.4 · Réserve majeure sur l’énoncé.** La condition (2) impose un poids infini aux couples de sommets distincts sans arête. Sa réciproque ne figure pas dans le texte. Si le préfixe ou le suffixe coûte déjà l’infini, améliorer le segment central peut laisser le poids total inchangé. La preuve précise l’hypothèse de finitude utile, puis un contre-exemple acyclique réfute l’affirmation générale.

**Q1.9 · Donnée insuffisante dans le cas général.** Deux graphes différents peuvent fournir la même matrice des poids et demander deux listes différentes. Les corrigés traitent la distance finie, le cas usuel où les arêtes ont toutes un poids fini et le cas où l’adjacence est connue en supplément. La reconstruction par découverte en sens inverse empêche de tourner sur un cycle de poids nul.

**Q1.10 · Justification indépendante de l’existence des distances.** Les minima utilisés dans le test portent sur des longueurs bornées et des origines quelconques. La stabilisation fournit une inégalité par arête, dont la somme exclut tout cycle négatif. Cela couvre les composantes inaccessibles depuis un départ fixé.

**Q2.8 à Q2.8.3 · Bornes et diagonale.** Les boucles concernent les sommets diagonaux appartenant au rectangle. Elles conservent le propriétaire. Le choix du multiple par partie entière donne un reste strictement positif, même en cas de divisibilité. La preuve du gain sur le complément établit l’exclusivité demandée en 2.8.3.

**Q2.11 à Q2.13 · Retour strictement positif.** Les deux inclusions reliant l’attracteur positif aux prédécesseurs de l’attracteur ordinaire sont démontrées. La réciproque permet la négation utilisée en Q2.13. Le rang du joueur 1 diminue strictement après chaque visite à la cible.

**Q2.15 à Q2.20 · Stratégies uniformes.** Le raccordement des stratégies traite aussi les parties qui ne passent que finitement souvent chez le joueur 0. L’induction distingue le graphe initial, la sous-arène induite sur le complément de la région de 1 et celle qui subsiste après retrait de l’attracteur. Le test final restreint les couleurs sur le cycle et laisse le préfixe libre.

## Figures et vérifications locales

L’extraction textuelle ne reproduit aucun des dessins. Les agrandissements du scan ont permis de lire tous les éléments nécessaires. Aucune flèche, valeur ou couleur n’a été supposée.

- **Q1.2, figure 1, page imprimée 3.** Les huit flèches ont été relues, notamment les diagonales de 3 vers 1 de poids $-1$ et de 2 vers 4 de poids 2. Le calcul par longueurs et celui par pivots donnent les mêmes seize distances.
- **Q2.1.1 et Q2.1.2, figure 2, page imprimée 4.** Chaque carré impose le retour au cercle central. La visite initiale compte dans le premier jeu. Pour le second, on distingue une partie compatible avec les coups imposés à 1 d’une stratégie fixée pour 0.
- **Q2.14, dessin de la page imprimée 6.** Le repérage par lettres distingue les deux sommets de couleur 2 et les deux sommets de couleur 3. Les quinze flèches sont consignées dans les deux solutions. Les 27 stratégies de 0 et les 4 de 1 donnent 756 trajectoires à examiner pour les sept départs, arrêtées à la première répétition. Le calcul par retours de Q2.20 retrouve les mêmes garanties pour chacune des stratégies. Les preuves couvrent en outre toutes les réactions adverses compatibles.

Des contrôles complémentaires ont été effectués en mémoire, sans accès réseau.

- **Q1.6, Q1.8 à Q1.10.** Sur les 4 096 matrices à trois sommets de diagonale nulle et de poids hors diagonale pris dans $\{-1,0,1,\infty\}$, le test par longueurs concorde avec la détection par diagonale négative après les mises à jour de Floyd-Warshall. Les distances et les parcours de reconstruction ont été vérifiés sur les 1 905 cas sans cycle négatif, en interprétant les poids infinis hors diagonale comme des absences d’arêtes.
- **Q2.8.** Le calcul des positions gagnantes par récurrence sur les coups possibles a été comparé au critère de la partie entière pour les 40 000 couples de coordonnées comprises entre 1 et 200. Pour les 24 644 couples gagnants pour le joueur qui a la main, le multiple proposé est légal et transmet une position perdante.
- **Q2.11 à Q2.13.** Sur les 21 952 combinaisons à trois sommets de listes de sorties non vides, de propriétaires et de cibles, les tests ont vérifié l’identité sur l’attracteur positif, la décroissance des ensembles de cibles, les sorties du point fixe et les contraintes de rang dans le complément.

## Forme

Le brut ne contient aucun encadré pédagogique. Le guidé comporte 67 indications, une à trois par solution, et mesure environ 2,08 fois le brut en caractères. Les contrôles de structure et de densité, la vérification des délimiteurs, des relations en bloc et des caractères de contrôle ainsi que le rendu local avec KaTeX ont été effectués. Le moteur Markdown du dépôt laisse apparents les séparateurs des tableaux à barres verticales. Les listes et le tableau à chasse fixe de Q2.14 évitent ce défaut. Le rendu du guidé donne bien 36 solutions repliables.

Les deux réserves de fond sur l’énoncé sont explicitées dans chaque corrigé. La lecture du scan n’a laissé aucune incertitude graphique qui limite une réponse.
