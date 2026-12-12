# Centrale-Supélec MP — Informatique commune 2020 · Revue

## Périmètre de la relecture

Les deux corrigés ont été rédigés directement à partir des huit pages de `data/sources/annales/centrale-supelec_mp_informatique-commune_2020/sujet.txt`, annexe Python et SQL comprise. Les exemples publiés ont servi uniquement pour la forme. Il s’agit d’une relecture des deux versions produites, sans copie antérieure à noter ni rapport de jury invoqué.

Les **32 questions** sont traitées dans l’ordre. La partie I couvre Q1 à Q6, la partie II Q7 à Q18, la partie III Q19 à Q25 et la partie IV Q26 à Q32. Les codes Python et SQL sont identiques dans les deux versions. Le guidé contient 44 indications, avec au moins une piste avant chacune des 32 solutions.

## Lecture des figures et du texte

- **Figure 1, page 1.** Les photographies du surfeur et les détails des vignettes ne sont pas restitués dans le texte. La légende et la définition de la photomosaïque suffisent. Aucune conclusion sur la qualité visuelle de ces images n’est utilisée.
- **Figure 2, pages 2 et 3.** Les nuances de gris du dessin manquent. Le tableau numérique `img1` de la page 2 donne cependant les 24 intensités et la page 3 précise la valeur de `img1[1, 5]`. Les exemples du guidé sont calculés sur ces données.
- **Figure 3, page 3.** Les notations de largeur, hauteur et nombre de pixels se retrouvent dans le paragraphe qui précède le schéma. Elles déterminent sans ambiguïté les dimensions d’entrée et de sortie.
- **Figure 4, page 5.** Le texte ne conserve pas fidèlement les traits de liaison et les italiques du schéma. La description détaillée des cinq tables indique les identifiants, les rôles et les clés composées. Les jointures s’en déduisent.

Aucune réponse ne dépend d’une lecture graphique incertaine.

## Points de vigilance

| Questions | Enjeu et traitement retenu |
|---|---|
| Q3 | La conversion de 280 suit la convention de réduction modulo 256 de l’énoncé. L’installation locale de NumPy 2.5.3 lève `OverflowError` sur `np.uint8(280)`. Le reste explicite permet de reproduire le calcul attendu dès la première affectation. |
| Q4 à Q6 | L’arrondi précède la conversion en octet. La réduction de l’axe des couleurs préserve l’ordre hauteur puis largeur. |
| Q8 à Q11 | Les dimensions sont multipliées avant la division entière. Le coût d’une moyenne comprend la lecture de tout le bloc. |
| Q12 et Q13 | La somme maximale de 50 millions d’octets vaut 12 750 000 000. Le stockage en `np.uint64` et les additions en entiers Python évitent le dépassement sur les données considérées. |
| Q14 à Q18 | Page 4, la phrase précédant `réductionSommation1` inverse la divisibilité. On retient les rapports entiers $H/h$ et $W/w$, cohérents avec II.C, les deux programmes et le sens de la réduction. On distingue le coût de la table de celui de son utilisation, ainsi que la mémoire auxiliaire de la mémoire totale. |
| Q19 à Q23 | Les deux rôles d’une personne sont distingués. En Q23, le groupe de deux est compté avant toute restriction par prénom. Les prénoms ne sont pas des clés, d’où la réserve sur les homonymes. |
| Q24 et Q25 | Le modèle proposé choisit un libellé par notion et par langue, sans ambiguïté dans une même langue. Il faut renseigner chaque traduction pour obtenir la même couverture dans toutes les langues. |
| Q26 à Q30 | Le plus proche voisin permet aussi d’agrandir la source. Les différences sont calculées sur des entiers signés et les écritures dans les vues ne modifient ni la source ni la banque. |
| Q31 et Q32 | Les indices représentent des vignettes distinctes. La banque est supposée non vide et sans doublons. La stratégie garantit le maximum de diversité. La séparation est mesurée en pas de grille, avec un seuil de deux par défaut et une règle de repli locale. Elle ne garantit pas une répartition globalement optimale. |

## Vérifications effectuées

Les essais ont été réalisés localement en mémoire, à partir des blocs extraits des deux Markdown.

- **Python.** Les dix blocs de chaque version ont été exécutés. Les contrôles couvrent le blanc, les arrondis, les formes et les types, le passage au gris et les différences extrêmes entre noir et blanc. Pour une vignette de 500 × 375 pixels, la distance entre ces deux extrêmes vaut 47 812 500 dans chaque sens.
- **Redimensionnement.** Par version, 2 593 redimensionnements au plus proche voisin ont été comparés à une indexation directe. Les tables ont été vérifiées par deux cumuls successifs. Sur 520 réductions par facteurs entiers, les trois programmes de l’énoncé coïncident avec le calcul indépendant par blocs, y compris pour les demi-entiers de `img1`.
- **SQL.** Les six requêtes ont été exécutées sur une base SQLite en mémoire avec des données d’essai. Les cas comprennent une date de part et d’autre du changement d’année, un cliché à minuit le 1er janvier 2006, un auteur figurant sur son cliché, des homonymes, un tiers sur la photo du couple et plusieurs mots-clés de même texte. Les quatre traductions de « montagne » restituent les mêmes identifiants.
- **Placement.** Les 400 constructions testées par version couvrent le placement libre et quatre seuils de séparation, avec des banques plus petites, égales ou plus grandes que la grille. Les contrôles portent sur le choix du minimum admissible, le nombre d’indices distincts, l’espacement, l’intégrité des entrées et le cas d’une seule vignette. L’exemple de grille uniforme de Q32 a été reproduit.
- **Forme.** Les titres et la numérotation ont été confrontés à la source. Les contrôles communs de `scripts/verifier_corriges.py` et le contrôle de densité ne signalent aucune anomalie. Les formules des deux versions ont été rendues par KaTeX en mode strict. Les blocs mathématiques sont appariés et ne contiennent chacun qu’une relation.

**Limite des essais.** Les grandes dimensions d’impression ont servi aux calculs de taille et de complexité. Les essais de placement utilisent de petites images pour vérifier chaque décision. Ils ne mesurent pas le temps de construction d’une mosaïque de 300 millions de pixels sur la banque réelle.
