# Bac technologique STI2D — Bac STI2D 2024 - Innovation Technologique et Eco-Conception 2024 · Revue du corrigé

## Périmètre

Rédaction originale et relecture des deux versions à partir de l’intégralité de `sujet.txt` et des figures du `sujet.pdf` déposés dans le même dossier d’annales. Les numéros de page ci-dessous sont ceux imprimés dans le sujet. Le corrigé traite les 29 questions de la partie commune et les 25 questions de l’enseignement spécifique, dans l’ordre de l’énoncé. Les documents réponses sont complétés sous forme de listes, d’une table de vérité et de consignes de tracé dans les deux Markdown.

## Figures et limites de l’extraction texte

| Questions | Élément absent ou incomplet dans le texte | Lecture locale et traitement |
| --- | --- | --- |
| Q1.1 et Q1.2 | Diagrammes DT1 et DT2 | Le PDF donne les parts de chaque mode p. 11. Le bloc « Permettre un débit » p. 10 indique 1 500 personnes par heure et par sens et un passage possible à 2 000. Le DT3 permet de vérifier le choix du 3S. |
| Q1.4 à Q1.5 | Comparatif DT4 et communication DT5 | Les valeurs de 300 et 10 g de CO₂ par kilomètre et par passager sont lues p. 11. Le facteur annoncé de 30 est lu p. 12, puis vérifié par calcul sur la même base. |
| Q2.2 à Q2.4 | Chaînes d’énergie du DR1 et graphes de vitesse du DT7 | Les flux et rendements élémentaires sont lus au DR1 p. 18. Le plateau de V2 à 6,8 m·s⁻¹ et le retour final à vitesse nulle à environ 500 s sont lus p. 13. La durée est une lecture graphique. |
| Q3.1 à Q3.3 | Symboles du plan DT8 et cotes du profil DT9 | Le plan p. 14 montre deux groupes de cinq places PMR dans le parking principal, près de l’accès à la gare. Le profil p. 15 donne les altitudes de 144,414 m et 145,649 m aux profils 1N et 6N et les cotes horizontales totalisant 32,070 m. |
| Q4.3 et Q4.5 | Schéma du champ de la caméra et diagramme d’exigences | Le schéma p. 8 confirme la construction en deux triangles rectangles avec un angle total de 70°. Les documents DT1 et DT10 donnent le niveau « identification dans de bonnes conditions » et le seuil de 40 pixels. |
| Q5.1, Q5.2, Q5.4 et Q5.5 | Exigence thermique, trajets d’air et cases de l’algorigramme | Le DT1 p. 10 prescrit les écarts de +2 °C et +5 °C. Les grilles et ventilateurs sont repérés sur DT11 et DR5, p. 17 et 21. Le DR6 p. 22 permet de repérer la case commune « Arrêter VEX » des deux branches du mode NORMAL. |
| QA.4 à QA.7 | Triangle de forces, directions et échelle du DRS1 | La construction s’appuie sur le triangle p. 25 et sur le dessin p. 35. Le poids part de G et reprend la longueur de la flèche étalon. La mesure relative de la flèche de traction donne environ 26 kN. La projection du poids selon la pente confirme cet ordre de grandeur. Les longueurs mesurées sur la figure varient avec le format d’impression. |
| QB.7 à QB.9 | Carte de contraintes du DTS5 | Les deux repères p. 34 donnent 350 MPa dans un toron et 1,302 MPa dans l’âme en polycarbonate. Le calcul de sécurité de l’âme utilise cette valeur relevée au point indiqué. |
| QC.5 | Exposant du rapport total aplati dans l’extraction | La p. 29 confirme la puissance de base 1,2 et d’exposant égal au nombre de pneus diminué de un. Le calcul concorde avec le nombre de liaisons poulies-courroies en série. |

## Cohérence des données et des arrondis

- **Q1.3, Q2.4 et Q2.10.** Le résultat de 7 min repose sur le modèle simplifié à 7,5 m·s⁻¹ avec 20 s d’arrêt. Les durées de 560 et 500 s sont celles des profils à 6 et 6,8 m·s⁻¹ du DT7. Les durées sont reprises dans les questions correspondant à leur scénario.
- **Q2.3, Q2.6 à Q2.9.** Le rendement global de 95 % est imposé par l’énoncé dans l’étude à deux vitesses. Le calcul de puissance mécanique à vitesse non arrondie donne 917,626 kW, cohérent avec les 917,6 kW du DR3. Cette dernière valeur sert de base au calcul électrique et l’économie est arrondie au centime à partir du tarif fourni.
- **Q4.3 à Q4.6.** La géométrie donne 8,40 m environ en Q4.3. La suite reprend successivement les valeurs imposées de 8,5 m et de 0,32 cm par pixel. Le résultat pour le visage est donc de 50 pixels dans les conditions retenues.
- **QA.3 à QA.8.** Le calcul avec 34 passagers donne 65 923,2 N. La construction et les projections de QA.4 à QA.7 utilisent les 67 000 N imposés pour le tracé. Le couple de QA.8 se calcule avec les 26 000 N donnés pour cette question.
- **QB.2 à QB.9.** Le seuil de section est calculé pour l’effort maximal de 320 kN. Les 170 MPa de QB.4 sont la donnée prescrite pour le calcul de l’allongement. La simulation sous 320 kN fournit ses propres contraintes dans les torons et dans l’âme. Les valeurs sont utilisées dans les vérifications correspondantes.

## Contrôle éditorial

Les deux versions reprennent les 54 repères et les 54 solutions. Chaque solution du guidé est précédée d’indications, et sa longueur est d’environ 1,9 fois celle du brut en caractères. Les blocs mathématiques contiennent chacun une seule relation. Les formules en ligne et en bloc ont été vérifiées avec KaTeX en mode strict.
