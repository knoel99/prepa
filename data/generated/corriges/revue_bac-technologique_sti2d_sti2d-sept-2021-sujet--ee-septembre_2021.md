# Bac technologique STI2D — STI2D sept-2021-sujet -EE (septembre) 2021 · Revue

Relecture des deux corrigés originaux à partir de l’intégralité de « sujet.txt » et des figures du PDF local de la même épreuve (21-2D2IDEEME3). Les pages citées sont celles de la pagination de l’épreuve, de 1/39 à 39/39. Les 26 questions de la partie commune et les 27 de la partie spécifique sont couvertes. A et B sont obligatoires. Les deux choix C et D sont corrigés pour permettre de travailler l’un ou l’autre.

## Limites de l’extraction texte

Le texte perd les courbes, certains tableaux inclus comme images et une partie des connexions des diagrammes. Les méthodes de lecture figurent dans les corrigés et les résultats graphiques sont donnés à la précision du PDF local. Les tracés à reporter sur les documents réponses sont décrits par leurs blocs, leurs ports ou leurs branches.

| Questions | Limite du texte et élément vérifié |
| --- | --- |
| Q1.1 à Q1.4 | L’histogramme du DT1 (p. 11) donne 466 pour le fioul, 222 pour le gaz et 180 pour l’électricité, en kg éq. CO₂/MWh utile. La valeur 37 est la moyenne de la filière bois. Les parts d’utilisation sont lisibles dans le tableau textuel. |
| Q2.2 à Q2.4 | Le diagramme circulaire du DT1 (p. 12) donne 29 % pour le résidentiel et 25 % pour la route. Le texte fournit les proportions pour le bois et les foyers ouverts ainsi que le facteur huit. |
| Q3.5 à Q3.6 | Le DT6 (p. 15) a été lu à la dernière graduation, 2019. La production est d’environ 1,67 Mt et la consommation de 1,80 Mt. Le nombre de foyers calculé est un ordre de grandeur hérité de cette lecture. |
| Q4.1 | Le DR1 (p. 17) a été relu pour suivre les trajets des informations de température, des granulés et de la chaleur. Le trait « Chaleur » est explicite entre la chambre de combustion et l’échangeur. L’eau et les fumées sont des flux matériels qui transportent de l’énergie thermique. |
| Q4.2 | La programmation (p. 8) fixe la consigne de confort à 20 °C après 5 h. Les axes du DT7 sont extraits sans les courbes. Le PDF (p. 15) donne environ 42,4 °C à 7 °C extérieur, d’où 43 °C à l’entier supérieur. |
| Q4.6 | Les caractéristiques du DT8 (p. 16) sont incluses comme image. La vitesse de sortie est de 3 tr/min, valeur également donnée à vide par le DTS1. |
| Q4.8 à Q4.11 | La droite et la bande grisée du DT9 (p. 16) donnent un rapport massique d’environ 7,7 et des seuils de 1,2 et 1,4. Le DR2 (p. 18) fixe les branches de l’algorigramme et les corrections de consigne de dix unités. |
| QA.1 | Le DRS1 (p. 37) permet de suivre les segments électriques et mécaniques propres à la vis de dosage. |
| QA.2 à QA.8 | Sur le DTS2 (p. 29), le courant et le couple sont lus sur des courbes dont les pentes sont fortes près de 2 900 tr/min. Le DTS3 (p. 30) fournit les afficheurs et les deux graphes de durée et d’énergie, avec un curseur commun à 20,664 s. Les valeurs lues sur une courbe sont signalées comme approchées. |
| QB.3 à QB.6 | Les interfaces du DTS4 (p. 31) donnent 5,58 °C pour le paramètre extérieur, 19 °C pour la consigne de confort, et 4 704 et 4 147 kWh/an pour la combustion et la chaleur utile. Le DRS4 (p. 38) matérialise les deux entrées et les quatre sorties. Le PDF (p. 24) rétablit la définition de l’efficacité, chaleur utile divisée par l’énergie totale consommée. |
| QC.1 à QC.4 et QD.1 | DRS5 et DRS6 (p. 39) donnent les ports et les valeurs des liaisons de puissance. Les tracés de tension du DTS6 et du DTS7 (p. 33–34) permettent d’estimer la crête de $V_{P2}$ et le plateau de $V_{P3}$ à environ 17 V. |

## Points vérifiés au cours de la relecture

- **Q1.3.** La pondération utilise les parts de foyers comme le demande le tableau du sujet. Un inventaire national en tonnes demanderait en plus les quantités de chaleur fournies par chaque énergie.
- **Q2.4.** Le facteur huit s’applique au poste « foyers ouverts », qui émet 11,6 unités sur 100 au départ. Après remplacement, ce poste représente 1,45 unité sur cette même base. Les émissions totales diminuent de 10,15 % et la part de ce poste dans le nouveau total est d’environ 1,6 %. Les calculs supposent un service de chauffage et des émissions des autres postes inchangés.
- **Q3.4.** La masse volumique du DT4 est utilisée avec la plage de volumes utiles du DT5. Le choix d’un réglage offrant au moins 4,11 m³ suffit à justifier le silo. Le DT5 donne les capacités extrêmes et la plage de hauteurs.
- **Q4.2 à Q4.4.** Le calcul suit la consigne du départ chauffage lue au DT7 et l’écart avec le retour à 23 °C donné dans la question. Le DT3 indique aussi une plage de température d’utilisation de la chaudière de 60 à 85 °C. Les données du sujet permettent le bilan de chauffe demandé. Une validation de la température de fonctionnement réelle de l’appareil demanderait le schéma hydraulique de l’installation.
- **Q4.7 à Q4.8.** 420 g correspondent à 5,6 cycles équivalents avec le dosage maximal. Le corrigé précise l’effet de six déclenchements selon que le dernier dosage est fractionnable ou qu’un cycle complet est imposé. Pour Q4.8 et Q4.9, le calcul d’air suit la dose de 75 g par cycle donnée par l’énoncé.
- **Q4.11.** Le texte annonce 2 450 tr/min au maximum et le graphique du DR2 se termine à 2 500 tr/min. Les conditions à compléter dépendent du sens de variation de la vitesse avec la consigne et des limites de la zone idéale.
- **QA.2 à QA.6.** On trouve 20 % pour le rendement du réducteur simulé alors que la fiche constructeur indique 25 %. Le rapport de vitesses est bien de 1/1 000. La validation du modèle de moteur s’appuie sur la proximité du couple et de l’intensité au point de fonctionnement, avec une précision de lecture limitée sur le DTS2.
- **QA.7 à QA.8.** Le curseur du DTS3 situe un tour vers 20,664 s et donne 839,3 J cumulés à cette date, soit 0,233 Wh. La pente de la courbe est proche de 40,62 W. L’afficheur de puissance active donne 41,16 W et le produit de cette valeur par la durée donne environ 851 J sous l’hypothèse d’une puissance constante. Les deux résultats sont rattachés à leurs modes de lecture respectifs.
- **QB.2, QB.3 et QB.5.** Le calcul électrique utilise les 182 jours imposés en QB.2. Les dates affichées dans DTS4, du 1er novembre 2020 au 30 avril 2021, couvrent 181 jours calendaires. Le scénario de QB.3 est comparé à la moyenne simple des six températures mensuelles, comme le confirme le paramètre de 5,58 °C. Les branches électriques préremplies du Sankey totalisent 200 kWh/an alors que le calcul saisonnier donne 200,564 kWh/an.
- **QB.6 et QB.7.** Le calcul de l’efficacité inclut l’électricité des auxiliaires dans l’énergie totale consommée. La comparaison utilise les 70 % fixés dans la partie B. Les 75 % donnés en Q3.2 s’appliquent au calcul de chaleur de la partie commune.
- **QC.5 et QC.6.** La batterie a une tension nominale de 12 V. Le DRS6 spécifie 13,8 V en sortie de modulateur pour la recharge. Le courant moyen calculé est de 11 A et le contrôle de puissance s’effectue à 13,8 V.
- **QD.3 à QD.6.** L’énergie à comparer côté batterie inclut les pertes de l’onduleur. Le dépassement de 48 h est d’environ 2 h 20 pour la batterie en option, avec la consommation de secours donnée dans le sujet.
