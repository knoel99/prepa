# Revue — Bac technologique STI2D — 2023-SIN - Ecojoko 2023

## Sources et portée

Le `sujet.txt` a été lu intégralement, de la consigne d’oral au DTR6. Les deux corrigés ont été rédigés directement à partir de ce sujet. Le `sujet.pdf` du même dossier, code 2023-10-SIN, a servi à vérifier les éléments graphiques absents de l’extraction texte. La revue porte sur les neuf questions et sur la cohérence des deux versions.

## Limites de l’extraction et traitement

| Questions | Ce que l’extraction texte laisse à vérifier | Contrôle effectué |
| --- | --- | --- |
| Q2 | La carte des sites nucléaires de la figure 2 est absente du texte. | Le tableau du DTR2 fournit directement la production mensuelle moyenne nécessaire au calcul. |
| Q3 et Q9 | Les diagrammes du DTR3 et du DTR4 figurent dans le texte par leurs légendes. Le texte de présentation donne le rôle général du capteur et de l’assistant. | Les diagrammes du PDF, pages 8 et 9, précisent les identifiants d’exigence, les noms des blocs et le sens des flux. Ils permettent de suivre les mesures électriques et les grandeurs de confort. |
| Q5 | Le texte donne les fréquences FSK et l’ordre des octets. Les oscillations de la figure 6 et leur découpage graphique sont absents de l’extraction. | Le signal de la page 4 est lu intervalle par intervalle à l’aide du DTR5, page 10. Après retrait des bits de début et de fin et remise en ordre des bits, on obtient `0x21F8`. Le flux est confirmé par le DTR4 et les 8 696 mA concordent avec la trame de la Q6. |
| Q6 | Les octets de la figure 7 sont présents dans le texte. La mise en évidence du code de l’abonné disparaît. | La page 5 confirme ce repère et les positions des codes `0x08` et `0x09`. Le DTR6 permet de décoder les champs caractère par caractère. |
| Q7 | Le texte conserve les noms des axes de la figure 8. Les courbes et les graduations se lisent sur le PDF. | Les plateaux et pics ont été lus sur la page 5. Les valeurs du frigo sont des approximations graphiques, autour de 300 et 380 W. Un pic du frigo, vers 7 000 s, coïncide avec le premier plateau du four. |
| Q8 | Les branches, les tests et les blocs en gras de la figure 9 sont absents du texte. | La page 6 précise les tests de 2 100 et 1 500 W ainsi que la mise à jour des compteurs. La puissance de 2 000 W pour le four seul vient du plateau de la figure 8. Le seuil de 100 W est une valeur proposée entre la puissance à l’arrêt et le minimum du frigo en marche. |

## Vérifications de fond

- **Q1–Q2.** La somme journalière de 1 247,8 Wh donne 455,447 kWh sur 365 jours. Le calcul national applique l’hypothèse propre à la Q2, soit 450 kWh par résidence. Le quotient utilise 6 000 GWh de production annuelle moyenne par réacteur. Il donne environ 2,19 réacteurs équivalents, ou trois réacteurs si l’on impose de couvrir le total avec des unités entières.
- **Q3 et Q5.** Le renvoi de la Q5 à « ibd figure 3 » est incohérent avec les légendes. Le diagramme de blocs internes demandé est celui du DTR4, légendé figure 4. La figure 3 est le diagramme d’exigences du DTR3. Le capteur acquiert les mesures électriques au disjoncteur, tandis que le flux radio demandé part du module communicant.
- **Q4 et Q6.** L’économie de 1,7 MJ concerne le cycle de vie de la coque. Dans le calcul de puissance, les 8 696 mA de la chaîne ASCII `08696` sont convertis en 8,696 A avant multiplication par 230 V. Le produit vaut 2 000,08 W avant arrondi.
- **Q7–Q8.** Les paliers du four et les valeurs en marche du frigo répartissent les puissances totales entre les quatre états de la figure 9. Le schéma additionne des énergies de dix secondes, en joules pour des puissances en watts.
- **Q9.** Les valeurs des Q1 et Q2 quantifient le gisement de consommation évitable dans le modèle du sujet. Le bilan net de la solution demanderait des données sur les économies effectivement obtenues et sur son cycle de vie complet.
