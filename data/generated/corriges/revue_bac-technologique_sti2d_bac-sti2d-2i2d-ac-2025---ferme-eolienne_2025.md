# Revue — Bac technologique STI2D — bac STI2D 2I2D AC 2025 - Ferme éolienne 2025

La revue porte sur les deux corrigés rédigés à partir du sujet du 18 juin 2025, référence 25-2D2IDACME1. Les 41 questions sont traitées dans l’ordre de l’énoncé, soit 26 dans la partie commune et 15 dans la partie Architecture et Construction. Le texte intégral et les documents techniques et réponses du PDF local ont servi à la vérification.

## Figures et limites de l’extraction texte

Les tracés à réaliser sur les documents réponses sont décrits par leurs points, leurs étapes ou leurs liaisons. Les valeurs ci-dessous proviennent des figures du PDF conservé dans le dépôt, lorsque l’extraction texte ne suffit pas.

| Questions | Document | Vérification et précision |
| --- | --- | --- |
| Q1.1 | DR1, p. 12 | Les symboles des habitations et le trait d’échelle sont lisibles sur le PDF. Un rayon de 2,5 fois la barre de 200 m laisse les habitations repérées en dehors des disques sur les deux plans. La vérification porte sur ces plans, à leur précision graphique. |
| Q3.2 | DR4, p. 13 | La légende graphique fixe le trait plein pour les recettes et le trait discontinu pour les dépenses. Les points de tracé sont calculés à partir des données du DT3. |
| Q4.1 à Q4.5 | DR5 et DR6, p. 14–15 | Le DR5 situe les trois étiquettes, les bornes A et B, ainsi que les liaisons de commande. La courbe du DR6 donne environ 1 000 kW à 5,5 m/s. Cette lecture est une approximation et représente la puissance du vent à l’entrée de l’éolienne. |
| Q5.2 et Q5.3 | DR7, p. 15, et énoncé, p. 7 | La zone 1 correspond au pied encastré. Le document ne donne pas d’échelle chiffrée des contraintes par zone. La formule mal extraite à la Q5.3 est le rapport de la limite élastique à la contrainte maximale. |
| Q6.1 et Q6.2 | DR8, p. 16 | Le préfixe du LAN, le masque et les adresses de la passerelle et du serveur sont lisibles sur le schéma. Les cinq adresses proposées sont un exemple valide. Les 247 adresses libres sont calculées pour les équipements adressés qui y figurent. |
| QA.2 et QA.5 | DTS2, p. 24 | Les cylindres ont pour diamètres 4,50 et 18,50 m et pour hauteur 1,20 m chacun. Le tronc de cône a une hauteur de 0,80 m. La surface de contact repose sur le grand diamètre. |
| QB.1 et QB.2 | DTS3 et DTS4, p. 25 | Le maximum de la carte dans la zone entourée est 140 km/h. À 38,9 m/s, l’interpolation sur la courbe donne un effort d’environ 585 kN. La précision de cette lecture influe sur l’entier demandé en B.2. |

## Points de vigilance à la relecture

- **QB.2 — arrondi près d’un seuil.** Le relevé de 585 kN donne un rapport de 11,96 environ, d’où l’entier 11. Avec une lecture plus grossière de 580 kN, le rapport dépasse légèrement 12. La limite pour pouvoir prendre 12 est un effort strictement inférieur à environ 582,9 kN. La vérification de non-glissement sans coefficient reste satisfaite pour ces lectures.
- **QC.1 et QC.3 — incohérence de distance dans l’énoncé.** Avec 500 m horizontalement et 89 m verticalement, la distance oblique vaut 507,86 m environ. Le DRS1 imprime 516 m à la dernière ligne de C.3, alors que le double de 256 m vaut 512 m. Les corrigés conservent la distance demandée à chaque endroit. La dernière case du tableau vaut 37 dB(A) après arrondi. À la distance calculée en C.1, l’arrondi est identique.
- **QC.3 à QC.5 — grandeurs acoustiques.** Le calcul en champ libre porte sur le bruit propre du parc. Le majorant d’environ 43,9 dB(A) s’obtient en additionnant cinq intensités dans l’hypothèse de sources indépendantes à la distance minimale. La vérification de l’émergence utilise les niveaux ambiants et résiduels du DRS2 et les seuils fournis par le sujet.
- **Q2.1, Q3.1 et Q4.6 — données de production.** Le calcul avec le facteur de charge, l’hypothèse financière de 25 000 MWh par an et le calcul avec un rendement global utilisent les données propres à chaque partie. Pour Q4.6, la puissance moyenne du vent de 1 MW par éolienne est imposée. La seule vitesse moyenne du vent ne suffirait pas à calculer cette moyenne de puissance sur une courbe non linéaire.
- **QA.3 à QB.3 — charge verticale et périmètre mécanique.** La charge calculée est voisine de 14 533 kN. Les vérifications au poinçonnement et au glissement emploient ensuite les 15 000 kN imposés. Les conclusions sur la fondation portent sur ces deux modes de sollicitation.
