# DNB Professionnelle — Mathématiques 2019 · Revue du corrigé

## Sources et couverture

Le corrigé a été rédigé à partir des huit pages du sujet 19PROMATMEAG1. La relecture a confronté les deux versions à l’extraction texte et vérifié les données graphiques dans le PDF présent dans le dépôt. Les deux versions suivent les 20 questions numérotées des six exercices et traitent les sous-questions a et b de l’exercice 3 et a, b et c de l’exercice 6. [Extraction texte](../../../../sources/annales/dnb_professionnelle_mathematiques_2019/sujet.txt) · [Sujet PDF](../../../../sources/annales/dnb_professionnelle_mathematiques_2019/sujet.pdf)

## Figures et limites de l’extraction

| Repère | Limite du texte | Vérification dans le PDF |
| --- | --- | --- |
| Exercice 1, Q1 et Q2, p. 7 | Le quadrillage, les contours de l’écran et son échelle manquent. | Le grand carreau représente 1 m dans les deux directions. L’écran mesure 18 m sur 10 m. L’image de 15 m sur 9 m laisse des marges latérales de 1,5 m et verticales de 0,5 m. |
| Exercice 3, Q2, p. 3 | Les nombres subsistent, mais la disposition des côtés et le codage de l’angle droit sont perdus. | Le rayon horizontal de 33 m est perpendiculaire à l’écran. Le rayon oblique de 34,7 m est l’hypoténuse. Pythagore et la tangente de 18° donnent chacun environ 10,7 m au dixième. |
| Exercice 4, Q1 et Q2, p. 8 | Les tableaux sont lisibles. Les graphiques et leurs graduations sont absents. | Le graphique du centre-ville donne environ 10 250 entrées en janvier et environ 9 200 en mars. Ces deux valeurs sont des lectures approchées. Le diagramme de la zone commerciale a deux bâtons à ajouter, en juin et en septembre, aux hauteurs exactes données par le tableau. |
| Exercice 5, Q2 à Q4, p. 4 | Les marques du schéma sont absentes et les symboles d’angles sont altérés. | Le triangle $BDH$ est rectangle en $H$ et l’angle de vision à la place A est bien $\widehat{BAC}$, de mesure 37°. L’angle issu du calcul à la place D est d’environ 94°. |
| Exercice 6, Q1, Q2 et Q3.c, p. 5 à 7 | Les blocs Scratch, les tests des propositions et les messages des vignettes sont absents. | Le PDF donne l’initialisation à 150, les deux tarifs du bloc C et l’ordre des demandes du bloc « lunettes ». Le rapprochement avec les cinq vignettes permet de reporter 5, 1, 4 en haut et 3, 2 en bas. Cet ordre correspond au fonctionnement attendu décrit ci-dessous. |

Les réponses à reporter dans les annexes sont données sous forme de cotes de tracé, de valeurs et de positions. Les cotes se lisent dans l’unité du quadrillage d’origine.

## Anomalies du programme imprimé

- **Exercice 6, Q3.c — mise à jour hors de la boucle.** La page 5 place la soustraction après le bloc « répéter jusqu’à ». Avec un compteur positif à l’entrée de la boucle, aucun bloc du corps ne modifie ce compteur. La condition de sortie reste donc fausse. En partant des 86 places de la question, le programme imprimé répéterait le message de 86 places. Le corrigé donne l’ordre des vignettes prévu par la question, avec un compteur décrémenté dans la boucle après l’achat.
- **Exercice 6, Q2 — contrôle de disponibilité incomplet.** La proposition C est celle attendue parmi les trois. Son calcul applique les bons tarifs et son test d’alerte compare le compteur à zéro dans le sens attendu. Pour refuser une commande trop importante avant le paiement, il faudrait comparer le total des billets demandés au stock disponible, puis déduire les billets uniquement si l’achat est accepté.

## Vérifications des calculs

- La couverture de l’écran vaut trois quarts de sa surface. Pour les bonbons, les sept verts se rapportent à des totaux successifs de 42, 28 puis 7.
- La cadence de 48 images par seconde est admissible à la limite. Pour l’angle à la place D, le calcul avant arrondi donne environ 93,96°, ce qui confirme le choix de la place A.
- Les deux totaux de fréquentation portent sur les huit mêmes mois. Ils valent 88 120 et 87 436 entrées. Les lectures approchées de janvier et de mars sont hors de cette comparaison.
- Les trois billets à 12 € et les quatre billets à 11 € font 80 €. Le calcul de stock retranche sept billets de 86, ce qui donne 79.
