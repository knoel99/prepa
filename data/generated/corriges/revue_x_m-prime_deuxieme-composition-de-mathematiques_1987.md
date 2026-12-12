# X-ENS M prime — Deuxième composition de mathématiques 1987 · Revue

## Source et périmètre

Le fichier `data/sources/annales/x_m-prime_deuxieme-composition-de-mathematiques_1987/sujet.txt`, lu intégralement, contient la notice UPS `m87xm2`. Il signale les variantes des options M′ et P′, sans reproduire les questions. L’identifiant `552210a87f999bf46b1e` de la source correspond à la deuxième composition commune répertoriée dans `src/bellecopie/corpus/banques_donnees/x_mathematiques_1987.py`.

L’énoncé a été lu en entier sur les six feuillets du fac-similé local `data/sources/annales/x_m-prime-p-prime_deuxieme-composition-de-mathematiques_1987/sujet.pdf`. Les trois pages du PDF présentent chacune deux feuillets en regard. La lecture du fac-similé a permis de vérifier les indications d’option, les blocs de II.3, les sommes de III.2 et les deux équations de IV.2, mal restitués dans l’extraction textuelle commune. Aucune figure ni formule utile au parcours M′ ne reste illisible.

La revue porte sur les deux corrigés rédigés à partir de cet énoncé.

## Correspondance avec le sujet

| Repères du corrigé | Repères du sujet | Contenu vérifié |
|---|---|---|
| Q1 à Q2 | I.1.a à b | Cyclicité et choix de la matrice élémentaire |
| Q3 à Q5 | I.2.a à c | Traces, diagonalisation, multiplicités et produit de deux générateurs |
| Q6 à Q9 | I.3.a à d | Dimensions, symétries, six intersections et images de plans |
| Q10 à Q12 | II.1.a à c | Produits de deux, trois et quatre facteurs |
| Q13 à Q15 | II.2.a à c | Trace des produits, base et commutant |
| Q16 | II.3 M′ | Construction par blocs du feuillet 3 |
| Q17 à Q18 | III.1.a à b | Similitude et changement simultané des signes |
| Q19 | III.2.a | Coefficients des deux tables de multiplication |
| Q20 à Q24 | III.2.b à f M′ | Trois endomorphismes, polynôme annulateur, traces, inversibilité et rang |
| Q25 à Q26 | III.3.a à b M′ | Similitudes simultanées et noyau |
| Q27 à Q29 | III.4.a à c M′ | Conjugaison complexe, déterminants, transposition et unitarité |
| Q30 à Q31 | IV.1.a à b | Changement orthogonal des générateurs |
| Q32 | IV.2 | Passage du premier ordre à l’équation des ondes |
| Q33 | IV.3 | Transformation de la solution et de son domaine |

Les encadrés P′ du bas du feuillet 2 et du haut du feuillet 4 sont des variantes réservées à cette option. Les mentions manuscrites des feuillets 4 et 5 réservent à M′ la suite de III à partir de la deuxième version de III.2.b. La partie IV est commune. Les 33 questions et sous-questions du parcours M′ sont traitées dans chaque version.

## Relecture mathématique

- **Q2 et Q23.** La matrice élémentaire qui extrait un coefficient par la trace porte les indices inversés. Pour $S$ non nulle, ce choix de $Y$ fait de $S\tau(Y)$ un multiple non nul de l’identité. L’existence d’une matrice non nulle dans l’image est établie séparément en Q24.
- **Q11 à Q16.** Les triplets suivent l’ordre des indices absents, de 1 à 4. Le bloc imaginaire du feuillet 3 porte $i$ en haut à droite et $-i$ en bas à gauche. Un calcul direct sur le modèle a contrôlé les seize carrés, les 256 traces de produits et les signes de l’exemple de Q13 repris en Q19.
- **Q19 à Q22.** Les facteurs situés de part et d’autre de la matrice variable ont leurs indices en ordre inverse. Leurs coefficients se compensent. La différence symétrique avec une partie fixée permute les seize indices, y compris l’indice zéro.
- **Q24 à Q26.** La trace de l’endomorphisme est calculée dans la base de seize matrices. Seul le terme d’indice zéro subsiste après regroupement. La trace du projecteur normalisé vaut 1. Le noyau retrouvé en Q26 est bien de dimension 15.
- **Q27 à Q29.** Le produit réel des trois premiers générateurs a pour carré $-I$. Sa relation avec les quatre matrices conjuguées a été contrôlée directement. La conjugaison coefficient par coefficient conserve l’ordre des facteurs. L’adjonction le renverse. La normalisation de $Q$ intervient après la preuve de l’unitarité de $V$.
- **Q30 à Q33.** La dérivée de la coordonnée spatiale $y_q$ par rapport à $x_p$ donne $t_{q,p}$. La somme sur $p$ reconstitue la ligne $q$ utilisée dans la définition de $C_q$. La transformation de la solution multiplie à gauche par $R^{-1}$ et son domaine est l’image réciproque de l’ouvert initial.

## Retouches et contrôles de forme

La relecture du brut a conduit à préciser les hypothèses sur la seconde famille en Q19 et le domaine des fonctions en Q32. Dans le guide, la définition de $S$ en Q23 a été reprise dans la solution afin que celle-ci soit lisible indépendamment de l’indication. La première indication de Q24 distingue la matrice de l’endomorphisme des matrices sur lesquelles il agit. Ces retouches sont mineures. Aucune question M′ n’est en suspens.

Les deux versions ont chacune 33 rubriques de solution, une présentation et un bilan. Le guide comporte 48 indications et sa taille en octets est voisine de 2,50 fois celle du brut. Les contrôles locaux ont porté sur la numérotation, les en-têtes, les délimiteurs, l’unicité de la relation par ligne de calcul et les caractères de contrôle. Les formules des deux corrigés ont été analysées sans erreur par KaTeX.
