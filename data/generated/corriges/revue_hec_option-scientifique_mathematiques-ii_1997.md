# Revue — HEC Option scientifique — Mathématiques II 1997

## Source et périmètre

Le fichier `sujet.txt` a été lu intégralement. Ses quatre octets sont quatre sauts de page. L’extraction ne contient donc ni texte ni formule.

Le registre local `src/bellecopie/corpus/banques_donnees/hec_maths_ii_historiques.py` situe le début de la session 1997 à la page 56 et celui de la session 1998 à la page 60. Les quatre pages du fac-similé ont été lues dans `data/sources/annales/hec_option-scientifique_mathematiques-ii_1997/sujet.pdf`. Elles portent les repères 1/4 à 4/4. La garde confirme l’option scientifique, la matière et la date du jeudi 24 avril 1997, de 8 h à 12 h.

**La lacune de l’extraction est entièrement levée par le fac-similé.** Les données, les matrices et les indices sont lisibles. Aucune question ne dépend d’une figure. Les deux corrigés ont été rédigés directement à partir de l’énoncé. La présente revue porte sur ces deux rédactions, sans attribution au jury.

## Concordance des questions

Les titres Q1 à Q29 sont communs aux deux versions. Chaque sous-question lettrée a sa propre solution. La numérotation imprimée reprend à 1 dans plusieurs sections et figure au début des solutions correspondantes.

- **Q1** traite le préliminaire et les trois demandes sur le modèle.
- **Q2 à Q5** couvrent la partie 1, questions 1), 2), 3) a) et b).
- **Q6 à Q10** couvrent la partie 1, questions 4) a) à c) et 5) a) et b).
- **Q11 à Q13** couvrent la partie 1, question 6) a) à c).
- **Q14 à Q18** couvrent la partie 2 A, questions 1), 2), 3) a) et b), puis 4).
- **Q19 à Q25** couvrent la partie 2 A, questions 5) a) à c) et 6) a) à d).
- **Q26 à Q28** couvrent la partie 2 B, questions 1) et 2) a) et b).
- **Q29** répond à la partie 2 C et à la question de la première page.

## Vérifications mathématiques

**Q1 à Q5.** Le modèle adopte la loi binomiale pour approcher le prélèvement sans remise. La loi d’arrivée occupe une colonne de la matrice. Les probabilités de cette colonne ont pour somme 1. La moyenne des états d’arrivée pondérés par ces probabilités redonne l’état de départ. Le rang zéro est traité à partir de la loi prescrite pour le premier prélèvement.

**Q6 à Q10.** Les valeurs propres associées à $Y_2$ et $Y_3$ sont respectivement deux neuvièmes et deux tiers. Les deux produits ont été vérifiés directement. Les quatre colonnes de la formule de $A^n$ ont été comparées aux puissances successives par calcul entier après suppression des dénominateurs, pour les rangs 0 à 20. La colonne d’indice 1 est bien la deuxième. La somme de ses deux masses centrales vaut $(2/3)^n$.

**Q11 à Q13.** L’hypothèse (H) intervient pour prolonger une histoire précise. La formule de la probabilité de rester dans les états 0 et 1 a été vérifiée aux rangs 1 à 25 par multiplication avec la sous-matrice correspondante. Avec un individu de type A sur trois initialement, la probabilité de franchir le seuil de 50 % au moins une fois vaut $7/15$. La probabilité d’absorption en 3 vaut $1/3$. Un passage par l’état 2 peut en effet précéder une absorption en 0.

**Q14 à Q25.** Les termes de poids nul sont traités sans conditionnement sur un événement de probabilité nulle. Pour chaque effectif de 2 à 35 et chaque état de départ, la somme des probabilités, le premier moment et l’espérance du produit des deux effectifs ont été contrôlés par sommation binomiale exacte. Le minimum intérieur vaut $N-1$, y compris pour $N=2$. Le majorant de coexistence redonne exactement la somme des masses centrales pour $N=3$.

**Q26 à Q28.** La valeur $T=0$ correspond à l’absence d’absorption et sa probabilité est démontrée nulle avant tout calcul de la loi. Les probabilités de première arrivée aux extrémités ont été recalculées à partir des seuls états intérieurs. La différence des probabilités de coexistence, la somme partielle avec son terme $-nv_n$ et les majorations ont été vérifiées pour chaque effectif de 2 à 10, chaque état initial intérieur et les rangs 1 à 20, soit 900 cas. Les solutions établissent la borne demandée sans chercher la valeur exacte de l’espérance.

**Q29.** L’absorption en temps fini et la permanence des états extrêmes justifient la stabilisation presque sûre. La convergence en loi seule ne suffirait pas. Avec quatre individus de type A sur dix au départ, les deux issues définitives ont pour probabilités respectives 40 % pour A et 60 % pour B.

## Contrôle éditorial

Les deux versions présentent 29 solutions dans le même ordre. Le guidé comporte 37 indications, des rappels de cours et des remarques de méthode. La vérification locale du rendu a conduit à remplacer deux tableaux Markdown par une colonne de probabilités et une liste par intervalles. Les formules et les replis du guidé ont ensuite été contrôlés avec le moteur du site.

**Aucune question omise et aucune incertitude de lecture résiduelle.**
