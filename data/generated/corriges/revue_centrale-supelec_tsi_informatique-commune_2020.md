# Centrale-Supélec TSI — Informatique commune 2020 · Revue

## Périmètre

Rédaction originale à partir des huit pages de `data/sources/annales/centrale-supelec_tsi_informatique-commune_2020/sujet.txt`, annexe Python et SQL comprise. Les deux versions couvrent **Q1 à Q32** dans l’ordre des quatre parties. La revue porte sur les solutions rédigées et les difficultés d’interprétation de l’énoncé. Aucune erreur n’est imputée à une copie antérieure ou à un rapport de jury.

## Lecture des figures et de l’énoncé

La transcription ne restitue pas les photographies de la figure 1 ni les nuances de gris de la figure 2. La première illustre le principe de la mosaïque. Pour la seconde, le tableau `img1` donne les 24 intensités et permet de refaire les calculs sans estimation visuelle. Les dimensions de la figure 3 sont définies dans le texte. Les cinq tables, leurs colonnes et leurs clés sont décrites sous la figure 4, ce qui permet de reconstituer les jointures malgré la perte des traits et de l’italique. **Aucune réponse ne dépend d’une mesure graphique manquante.**

| Repère | Difficulté et incidence | Traitement retenu |
|---|---|---|
| Q3 | Différence de comportement à l’exécution. Le NumPy local, version 2.5.3, lève `OverflowError` sur `np.uint8(280)`. | Les six réponses suivent l’arithmétique sur huit bits prévue en 2020. Pour reproduire le calcul, on réduit explicitement 280 modulo 256 avant la conversion. |
| Q14 à Q18 | La phrase placée après Q13 inverse le sens de la divisibilité. Une lecture littérale contredirait les quotients écrits et le code de réduction. | On retient les conditions de II.C. La hauteur de sortie divise celle d’entrée et la largeur de sortie divise celle d’entrée. |
| Annexe Python | La ligne sur `random.sample` attribue à tort l’exception au cas où la taille demandée ne dépasse pas celle de la séquence. | Aucun des algorithmes proposés n’utilise cette fonction. |

## Points de fond vérifiés

- **Q1 à Q6 et Q27.** La moyenne précède l’arrondi et la conversion en octets. Pour la distance, les deux pixels sont convertis en entiers Python avant la soustraction. Une conversion après soustraction conserverait une erreur de débordement.
- **Q7 à Q11.** La largeur imprimée donne 20 000 pixels. Les 40 colonnes et les 40 rangées conduisent à des vignettes de 500 × 375 pixels. Le coût de `procheVoisin` dépend du nombre de pixels produits, celui de `moyenneLocale` du nombre de pixels lus.
- **Q12 à Q18.** La somme maximale sur 50 millions de pixels dépasse la capacité de 32 bits. La table utilise 64 bits. Les soustractions entre sommes de bandes restent non négatives. La comparaison en mémoire distingue les entrées, la sortie et les tableaux temporaires. Le temps de précalcul est compté une seule fois pour plusieurs réductions de la même image.
- **Q19 à Q23.** Les prénoms fournis servent à la sélection. S’ils désignent plusieurs personnes et qu’il faut isoler un couple précis, leurs identifiants sont nécessaires. Pour Q23, le décompte porte sur tous les modèles du cliché avant intersection avec les deux conditions de présence.
- **Q24 et Q25.** Le modèle retient un libellé non ambigu par concept et par langue. Il faut renseigner toutes les traductions proposées. Les clés assurent l’unicité, tandis que la complétude relève de l’alimentation de la base.
- **Q26 à Q30.** Les dimensions sont positives et les vignettes ont toutes la même taille. La banque est non vide pour que le minimum existe. Les affectations portent sur des vues disjointes d’une nouvelle image. La source et la banque sont préservées.
- **Q31 et Q32.** Le critère de diversité compte les indices distincts. L’espacement est mesuré en cases par le maximum des écarts de ligne et de colonne. La preuve d’optimalité porte sur le minimum de ces distances entre répétitions. Elle ne s’étend ni à une distance en millimètres ni à l’erreur visuelle totale. L’affectation gloutonne dépend de l’ordre des groupes. Deux vignettes identiques stockées sous deux indices restent deux entrées.

## Contrôles locaux

Les blocs des deux fichiers ont été relus et exécutés en mémoire. Les données de contrôle extérieures à `img1` sont des exemples de test.

| Contrôle | Résultat |
|---|---|
| Python, Q2 à Q8 | Vérification du blanc, des 766 sommes possibles d’un triplet, de la forme et du type des gris, puis des indices de redimensionnement sur des images rectangulaires. |
| Table et réductions, Q10 à Q17 | Les trois fonctions du sujet coïncident avec une moyenne calculée directement par blocs sur 645 cas. Sur `img1` réduit à 3 × 2, les lignes valent `[76, 130, 122]` et `[202, 153, 123]`. |
| SQL, Q19 à Q25 | Les six requêtes ont été exécutées sur une base SQLite en mémoire. Les essais couvrent notamment la date de bascule, le mot-clé en double, les selfies, une troisième personne et les quatre langues de l’énoncé. |
| Placement, Q26 à Q32 | Contrôle des écarts extrêmes, des ex æquo et des choix par somme des distances. Sur 405 couples de tailles de grille et de banque, le nombre d’indices employés est maximal et, en cas de répétition, l’écart minimal atteint la borne démontrée. |
| Forme | 32 titres de question et 32 solutions dans chaque version. Les 47 indications du guidé précèdent les solutions. Les codes Python et SQL coïncident entre les deux fichiers. Le guidé dépasse deux fois la taille du brut. |

Les essais de placement utilisent de petites images. La durée de construction à l’échelle des 300 millions de pixels de Q7 n’a pas été mesurée. Les coûts indiqués résultent de l’analyse des boucles.
