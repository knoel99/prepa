# Centrale-Supélec PC — Informatique commune 2020 · Revue

## Périmètre

Le corrigé a été rédigé directement à partir des huit pages de `data/sources/annales/centrale-supelec_pc_informatique-commune_2020/sujet.txt`, annexe Python et SQL comprise. Les deux exemples publiés ont servi de repères de forme. Il s’agit d’une relecture des deux rédactions originales, sans copie distincte à noter ni attribution au jury.

Les quatre parties et les **32 questions** sont traitées dans l’ordre. Aucune réponse ne reste en attente d’une donnée graphique.

## Points vérifiés et arbitrages

- **Q3 — Écart de version déterminant pour l’exécution.** L’arithmétique sur huit bits attendue en 2020 donne 24 pour `a`, puis 8 pour la somme et 40 pour la différence. Avec NumPy 2, la conversion directe de 280 en `np.uint8` échoue. Les deux versions donnent les six réponses dans la convention du sujet et indiquent comment reproduire la valeur initiale.
- **Q4, Q6 et Q27 — Risque majeur de dépassement.** La moyenne est calculée avant l’arrondi et la conversion en octets. Pour la distance, les deux valeurs sont converties en entiers Python avant la soustraction. La même précaution protège le cumul.
- **Q12 à Q16 — Capacité et sens de la divisibilité.** Une image blanche de 50 millions de pixels atteint 12 750 000 000 dans la dernière case de la table. Le stockage retenu est `np.uint64`. La phrase qui précède `réductionSommation1` inverse le sens de la divisibilité. On suit les quotients entiers $H/h$ et $W/w$, cohérents avec II.C et les deux programmes. Les dimensions de sortie divisent celles d’entrée.
- **Q15 à Q18 — Périmètre des coûts.** La table est fournie aux deux réductions. Sa construction est comptée séparément. Les coûts mémoire distinguent les temporaires, la sortie et les entrées. Les différences de bandes restent positives ou nulles avec le parenthésage proposé.
- **Q20 à Q23 — Identité et exclusivité.** Le prénom n’est pas une clé. Les requêtes appliquent les critères disponibles et précisent la limite en cas d’homonymie. En Q23, le comptage porte sur toutes les présences avant intersection avec les deux ensembles de photos. Une personne supplémentaire est ainsi détectée.
- **Q24 et Q25 — Choix de modélisation.** Chaque notion possède un libellé par langue prise en charge. On impose l’unicité du couple langue-texte. La présence de toutes les traductions est une condition d’alimentation de la base. La clé primaire seule ne garantit pas cette couverture.
- **Q31 et Q32 — Question ouverte.** Une vignette est identifiée par son indice. Deux entrées visuellement identiques resteraient donc distinctes. L’espacement est mesuré sur la grille par le maximum des écarts de ligne et de colonne. La preuve d’optimalité porte sur la diversité et, lorsqu’il faut répéter une vignette, sur l’écart minimal pour cette distance. Le choix glouton des images par somme des distances $L_1$ ne garantit pas une erreur visuelle globale minimale.

## Figures et limites de l’extraction

- **Figure 1.** Les photographies ne sont pas visibles dans le texte. La légende et l’introduction expliquent le principe de la mosaïque. Aucune couleur ni ressemblance n’a été estimée à partir du visuel.
- **Figure 2.** Les niveaux de gris de l’illustration ne sont pas lisibles. Le tableau `img1` est intégralement fourni page 2. Les exemples de réduction du guidé sont calculés à partir de ses 24 valeurs.
- **Figure 3.** Les définitions de la partie II donnent les largeurs, hauteurs et nombres de pixels des deux images. Elles permettent de retrouver les dimensions sans mesurer le dessin.
- **Figure 4.** L’extraction ne préserve pas les traits de liaison ni l’italique des clés. La description des cinq tables, notamment les deux clés composées, suffit à établir les jointures.

## Contrôles locaux

- Les **10 blocs Python et 6 requêtes SQL** sont identiques dans les deux corrigés. Les tests ont été exécutés en mémoire sur les blocs extraits de chacun des fichiers.
- Pour les images, les essais couvrent entre autres les conversions RGB, les dimensions non carrées, l’agrandissement, les pixels extrêmes et les égalités de distance. Sur **85 réductions**, les deux versions par sommation ont donné les mêmes valeurs que la moyenne locale directe. La table a aussi été comparée à des sommes cumulées suivant les deux axes.
- Les six requêtes ont été vérifiées avec une base SQLite en mémoire. Les cas comprennent la limite du 1er janvier 2006, un rapport proche de 4/3, un selfie collectif, deux homonymes et une troisième personne présente sur la photo. Les deux traductions testées en Q25 renvoient les mêmes identifiants.
- Pour `belleMosaïque`, **303 configurations** couvrent les côtés de 1 à 9 et les tailles de banque de 1 au nombre de cases augmenté de 2. Les essais vérifient la diversité, l’espacement, le choix de coût minimal parmi les candidats libres et la conservation des entrées. Les grands formats d’impression ont été traités par le calcul des dimensions et des coûts, sans construire l’affiche complète.
- Les deux fichiers comportent chacun 32 titres de question et 32 solutions. Le guidé contient **47 indications**, avec au moins une piste avant chaque solution. Le rendu Markdown et KaTeX a été contrôlé localement. Les formules en bloc ont chacune une seule relation et les matrices utilisent `pmatrix`.
