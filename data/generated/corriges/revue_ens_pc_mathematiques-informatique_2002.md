# ENS PC — Mathématiques-informatique 2002 · Revue

## Source et couverture

La notice `data/sources/annales/ens_pc_mathematiques-informatique_2002/sujet.txt` a été lue intégralement. Elle donne le titre « Autour des carrés latins » et identifie le cahier commun aux filières MP et PC. Elle ne contient aucune question. Le registre local `src/bellecopie/corpus/banques_donnees/ens_informatique_2002.py` associe le même document à la fiche MP-PC de mathématiques-informatique.

Le texte et les figures ont été lus sur les huit pages du fac-similé `data/sources/annales/ens_mp-pc_mathematiques-informatique_2002/sujet.pdf`. La garde porte les références UL 220 et J. 2035, la session 2002, le groupe I des filières MP et PC et les ENS de Paris et de Lyon. Les figures 1 et 2, respectivement aux pages 3 et 6, sont lisibles, tout comme le programme de la page 8. Aucune donnée graphique n’a été extrapolée.

Les deux rédactions suivent les **27 questions** du cahier. Les huit premières couvrent les matrices entières, les neuf suivantes les carrés latins et les dix dernières les hyper-rectangles. Les repères vont de Q1.1 à Q1.8, de Q2.1 à Q2.9 et de Q3.1 à Q3.10. Aucun passage n’est laissé en attente. La relecture porte sur les deux rédactions produites pour cette fiche. Aucun rapport du jury n’est invoqué.

## Points de relecture et corrections

- **Q1.1 à Q1.5 — Sens des opérations.** La multiplication à droite modifie les colonnes. Dans la figure 1, l’ensemble des candidats exclut la colonne zéro après le premier tour. La preuve de terminaison porte sur les pivots strictement positifs. Le facteur final est l’inverse du produit des opérations. La preuve d’unicité utilise la borne par le pivot de la ligne considérée.
- **Q1.7 et Q1.8 — Cas limites.** La première question utilise l’unimodularité de la matrice de départ. La seconde admet toute matrice entière et un module commun. Le module $1$ est traité avant toute conclusion sur la non-nullité du déterminant. Les colonnes de la matrice $B$ relèvent les classes des vecteurs de base.
- **Q2.4 — Erreur de justification corrigée dans les deux versions.** La première rédaction attribuait à tort une symétrie au carré d’ordre cinq. En effet, $L(2,3)=0$ tandis que $L(3,2)=1$. La vérification directe des cinq lignes et des cinq colonnes établit le caractère latin. Le neutre et le défaut d’associativité sont confirmés. Le minimum reste cinq.
- **Q2.5 à Q2.9 — Portée des résultats.** L’obstruction de parité concerne la table cyclique. Le carré eulérien diagonal d’ordre quatre utilise des permutations de la table de Klein. Le carré magique d’ordre trois montre que la réciproque de la construction de Q2.6 serait fausse.
- **Q3.1 et Q3.3 — Sortie de la procédure.** La figure 2 affecte la dernière case libre à chaque feuille, sans instruction de sortie. La transcription en Python transmet une copie immuable du tableau à cet instant. L’énumération conserve les boîtes distinctes et comprend le produit vide pour un seul symbole.
- **Q3.4 à Q3.7 — Tranches et indices.** Une tranche fixe exactement une coordonnée. Les multiplicités peuvent varier avec cette coordonnée. Dans la preuve de la cinquième propriété de Q3.7, on omet le côté d’indice $i+1$ pour comparer les produits jusqu’à l’indice $i$ inclus.
- **Q3.8 — Hypothèse manquante dans l’énoncé.** La page 7 autorise des coefficients entiers quelconques et annonce une diagonale strictement positive. En taille deux, avec $v_0=0$, $v_1=1$ et $s_0=-1$, la récurrence imprimée donnerait un second pivot négatif. Les solutions établissent la formule dans le cas positif utilisé ensuite, puis traitent les signes par des valeurs absolues. Si le dernier coefficient de la première ligne ou l’un des coefficients diagonaux de $S$ est nul, le déterminant s’annule et la forme de Q1.5 n’est plus définie. La diagonale a $d-1$ composantes.
- **Q3.9 et Q3.10 — Construction.** La descente utilise l’intégralité du quotient des produits initiaux établie en Q3.7. Le calcul $UB=L$ confirme la factorisation de l’inverse donnée page 8. La bijection de Q1.7 vaut sur la boîte des pivots. La divisibilité de chacun des côtés permet ensuite de paver la tranche entière. Les translations modulo les modules garantissent des effectifs égaux sur chaque pavé.

## Vérifications locales

Les programmes ont été relus depuis les deux fichiers Markdown. Les trois blocs Python sont identiques d’une version à l’autre.

- Les carrés latins affichés ont été contrôlés ligne par ligne et colonne par colonne. Les deux diagonales des deux carrés d’ordre quatre sont des permutations. Les codages des ordres quatre et cinq reproduisent les matrices données. Les sommes magiques des ordres trois, quatre et cinq valent respectivement 12, 30 et 60, avec chaque valeur attendue présente une seule fois.
- Pour `P`, 270 jeux de paramètres ont été comparés à l’énumération directe, y compris la capacité nulle. Pour les nombres de symboles 1, 2, 8, 9, 12 et 30, en dimensions 2 à 4, la comparaison par divisibilité a retrouvé les 371 tailles élémentaires sans doublon.
- Pour `construire`, le contrôle a porté sur tous les côtés de 1 à 5 en dimensions 2 à 4 et tous les nombres de symboles de 1 à 12. Les 1 729 cas compatibles donnent les bons modules et des effectifs uniformes sur les 20 655 tranches. L’exemple du sujet de taille $(15,10,6)$ pour 30 symboles donne en outre les multiplicités 2, 3 et 5. Deux cas de dimension cinq ont aussi été vérifiés.
- Les deux versions comportent chacune 27 rubriques de solution. Le guide répartit 55 indications avant les solutions. Le contrôle du rendu Markdown et des formules avec les bibliothèques du dépôt a été effectué en mémoire.
