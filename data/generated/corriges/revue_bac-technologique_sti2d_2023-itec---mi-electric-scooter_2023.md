# Bac technologique STI2D — 2023-ITEC - Mi Electric Scooter 2023 · Revue du corrigé

Les deux versions couvrent les neuf questions de l’oral de contrôle, code 2023-24-ITEC. La relecture s’appuie sur les neuf pages de l’extraction du sujet et sur les figures du PDF du même dossier.

## Limites de l’extraction texte

Le fichier [sujet.txt](../../../../sources/annales/bac-technologique_sti2d_2023-itec---mi-electric-scooter_2023/sujet.txt) conserve le texte des questions, les valeurs données dans l’énoncé et les tableaux DTR2, DTR4 et DTR7. Les données graphiques du DTR1, du DTR3, du DTR5 et du DTR6 ont été vérifiées dans le [PDF local du sujet](../../../../sources/annales/bac-technologique_sti2d_2023-itec---mi-electric-scooter_2023/sujet.pdf).

| Questions | Éléments utilisables dans le texte | Lecture effectuée sur le PDF |
| --- | --- | --- |
| Q1 et Q3 | Le DTR4 donne 30 km de portée. La vitesse et la durée mesurée permettent de calculer 20,8 km. | DTR1, p. 6. À l’intersection de la ligne « Travail » et de la colonne de distance moyenne par personne et par jour, on lit 22 km. Cette valeur permet de conclure dans les deux questions. |
| Q4 | L’énoncé fixe la capacité minimale à 12 A·h et la masse sans batterie à 11,6 kg. Le DTR2 contient les caractéristiques de chaque modèle. | DTR5, p. 8. Les exigences SysML donnent une masse totale inférieure à 15 kg, une tension continue de 36 V, 500 cycles avec une puissance maintenue au-dessus de 70 % et une autonomie d’environ une heure. |
| Q5 | Les 71 W du chargeur et les 5,5 h de charge conduisent à 0,3905 kWh dans le modèle retenu. Cette énergie est à multiplier par le facteur d’émission. | DTR3, p. 6. L’encadré sur le point 2020 indique 32,66 g de CO₂ par kWh. |
| Q6 | La fiche DTR4 donne une charge maximale de 100 kg. | DTR5, p. 8. L’exigence « Supporter l’usager » confirme 100 kg. |
| Q7 | L’énoncé donne les appuis A et B, la charge, la portée, le moment quadratique et l’expression de la flèche. | DTR6, p. 9. Le schéma situe la charge verticale au milieu de la poutre, à la distance $L/2$ de A. |

## Anomalies de l’énoncé et conventions retenues

| Question | Nature | Traitement dans les corrigés |
| --- | --- | --- |
| Q2 | Incohérence d’unités dans le rappel | Avec une capacité en A·h et une intensité en A, le quotient donne 0,918 h. Pour appliquer le rappel avec un temps en secondes, la capacité doit être exprimée en coulombs. Les deux calculs correspondent à environ 55 min. |
| Q3 | Référence quotidienne à reprendre de Q1 | La distance est calculée avec les 50 min de l’essai, puis comparée aux 22 km du DTR1. La conclusion vaut à la vitesse fixée par la question. |
| Q4 | Comparabilité des durées de vie | Les nombres de cycles du DTR2 sont utilisés pour vérifier le seuil du DTR5, comme le demande le sujet. Le choix de l’AML9182 porte sur les quatre critères listés. |
| Q5 | Hypothèse de puissance et périmètre d’émissions | Les 71 W sont pris comme puissance consommée constante pendant 5,5 h. Le produit des valeurs donne 12,75373 g de CO₂ avant arrondi. Le calcul couvre la production de l’électricité de recharge. La référence de 2 910 g correspond aux émissions de la voiture thermique sur le trajet. |
| Q7 | Inégalité inversée à la page 4 | Le terme calculé pour la flèche doit être inférieur à 1 mm. Dans le sens imprimé, la comparaison avec la limite donnerait une borne supérieure pour $E$. La relation de dimensionnement donne un seuil inférieur d’environ 14,8 GPa avec la charge de 1 128 N imposée pour Q7. |
| Q8 | Seuils issus de l’étude complète | Le choix de matériau emploie le seuil de 18 GPa et le minimum de 110 MPa donnés pour cette question. Quatre matériaux franchissent les deux seuils. Le bambou présente la plus faible empreinte par tonne parmi eux. |
