# Bac technologique STI2D — Bac STI2D-2I2D - 2026 - SIN - Plateau technique COMEX - Antilles Guyane 2026 · Revue

## Périmètre

Les 42 questions ont été relues dans leur ordre, avec les documents techniques et les trois documents réponses. Le texte intégral de `sujet.txt` a servi de fil de lecture. Les données graphiques manquantes ont été vérifiées dans le `sujet.pdf` local. Les références ci-dessous utilisent les folios imprimés.

## Figures absentes de l’extraction texte

| Document | Limite de `sujet.txt` | Données vérifiées sur le PDF |
| --- | --- | --- |
| DT1, p. 10 | Seul le titre du diagramme est extrait. | Dimensions de 8 m par 4 m, pompe de 1,5 kW, recyclage en citerne, limite de compression de 60 %, exigences du pont roulant et radier prévu de 47 cm. |
| DT6 et DT7, p. 13 | Le détail des crochets et les cotes des portées sont en image. | Crochet 13-8, CMU de 5 300 kg, masse de 4,8 kg. Portées 1 et 4 de 6 496 mm et 6 275 mm. |
| DT8, p. 14 | Les échelles des simulations sont absentes du texte. | Effort vertical et flèche maximale de 5,966 mm pour la portée 4. |
| DR1, p. 16 | L’extraction efface la distinction entre les cases grisées et celles à remplir. | Pour Q1.3, cases d’avril, juillet, septembre et novembre. Pour Q1.4, cases de mars, mai, août et décembre. Pour Q1.7, cases de juin et octobre. |
| Schéma de la chaîne d’acquisition, p. 21 | Le capteur et le convertisseur sont en image. | Capteur de 0 à 6 bar avec sortie 0 à 5 V. Convertisseur de 14 bits avec entrée 0 à 5 V. |
| DTS1, p. 23 | Le préfixe invités apparaît seul dans le texte. | Sous-réseau invités, dix stations, imprimante, NAS, routeur et trois autres sous-réseaux. |
| DTS2 et DTS3, p. 24–25 | Le tableau normatif et le graphique de pression sont en image. | Étendue de 0 à 500 kPa pour le cas classique et retour à 1 bar en fin de décompression sur la courbe de la séance type. |
| DTS5 et DRS1, p. 27–28 | Table ASCII et deux trames absentes de l’extraction. | Positions des adresses et des valeurs de pression relevées dans les trames. Décodage indépendant des octets en IPv4 et en ASCII. |

## Écarts du sujet et choix de correction

| Repère | Constat à la relecture | Traitement |
| --- | --- | --- |
| Q1.1 | La couche texte ajoute « 2 x 8 x 4 x 3,75 = 240m », absent du rendu visuel de la question. Le facteur 2 correspond aux deux petits bassins. | Le libellé demande le volume d’un petit bassin. On retient 120 m³ par bassin, puis deux remplissages annuels en Q1.2. |
| Q1.5 à Q1.8 | Le tableau mensuel donne 4 320 kW·h par an. Le texte fixe ensuite une base de chiffrage de 4 500 kW·h. | On utilise 4 500 kW·h pour le coût demandé en Q1.6, puis les douze consommations du DR1 et les douze facteurs de DT4 pour les émissions en Q1.7. Q1.8 compare les coûts et émissions du périmètre de l’exercice. |
| Q2.4 et Q2.5 | Le terme « taux de compression » est employé sans définition dans la question. | Le taux est exprimé en fraction de taille supprimée. Il faut retirer environ 34,9 % du volume brut. Le maximum de 60 % est lu avec cette convention. |
| Q3.5 | Le dépassement du seuil statique est formulé comme une inégalité stricte. | Le seuil calculé est de 6 270,8 kg. La charge de 6 300 kg est la donnée imposée à partir de Q3.6. |
| Q3.8 et Q3.9 | Le DT8 donne des flèches simulées de 4,821 mm et 5,966 mm. Q3.9 prescrit 5 mm et 6 mm pour le calcul. | Les indices sont calculés avec les déplacements prescrits. Le verdict porte sur la plage d’indices attribuée à la NF ISO 4306-1 dans l’exercice. Une attestation complète au regard de la NF EN 15011 demanderait d’autres vérifications. |
| Q4.1 et Q4.2 | Le volume de Q1.1 correspondrait à environ 120 t d’eau. La partie radier fixe une masse d’eau de 158 t et une surface extérieure de 40 m². | On utilise les deux données de la partie radier pour le poids et la pression, puis la ligne correspondant au sol rocailleux pour l’épaisseur. |
| QA.4 | DTS1 localise les équipements à réserver. Les adresses individuelles et les bornes de la plage DHCP restent à définir. | Le résultat de 241 adresses établit la capacité disponible. La conclusion suppose l’exclusion effective des treize réservations du pool dynamique. |
| QB.5 à QB.7 | Le schéma fournit les plages et la résolution nominales. La caractéristique du capteur est modélisée comme linéaire. | Le quantum est calculé avec les $2^{14}$ codes. La conclusion porte sur la compatibilité des plages et sur le pas de quantification. Une précision globale de mesure requerrait les erreurs du capteur et du convertisseur. |
| DTS4 et QC.1 à QC.3 | Dans le tableau d’exemple DTS4, `c0 a8 86 05` donne `192.168.134.5`. L’adresse imprimée `192.168.100.5` correspond à `c0 a8 64 05` dans la trame d’exemple. Le port `c0 02` vaut 49 154 et la suite `31 2e 37 30 30` se lit `1.700`. La trame d’exemple encode bien `21.20` avec les octets `32 31 2e 32 30`. Le cartouche d’indexation pour la ligne `0060` et la colonne `07` devrait indiquer `0067`. | DTS4 sert à localiser les champs. Toutes les valeurs demandées sont décodées à partir des deux trames du DRS1. |
| QC.4 et QC.5 | DRS1 donne deux requêtes sortantes, à 20 s d’intervalle. | Une hausse de 0,033 bar à ce niveau de pression indique la compression. Les requêtes établissent l’émission et les adresses établissent la possibilité de communication directe. Un état de réception du serveur ou un enregistrement en base nécessiterait une autre observation. |

## Vérifications

Les débits du DR2, les valeurs mensuelles du DR1 et leurs totaux, les charges, les indices de rigidité et les pas de conversion ont été recalculés à partir des données de l’épreuve. Les deux suites d’octets du DRS1 ont été décodées localement pour confirmer les deux adresses par couche et les valeurs `1.667` et `1.700`. Les deux corrigés conservent les 42 repères du sujet.
