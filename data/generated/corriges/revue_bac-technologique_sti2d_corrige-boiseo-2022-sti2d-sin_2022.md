# Bac technologique STI2D — Corrigé — boiseo 2022 sti2d sin 2022 · Revue

## Périmètre de la relecture

Le fichier `data/sources/annales/bac-technologique_sti2d_corrige-boiseo-2022-sti2d-sin_2022/sujet.txt` contient les **éléments de correction 22-2D2IDSINME1C**, sur 16 pages. La lecture inclut les documents réponses DR1, DR2 et DRS1 à DRS4. Les constats ci-dessous concernent cette source, son extraction en texte et les réponses rédigées.

Les consignes ont été vérifiées dans l’énoncé **22-2D2IDSINME1** conservé dans `data/sources/annales/bac-technologique_sti2d_boiseo-2022-sti2d-sin_2022/`. Les deux PDF locaux ont servi à relire les figures. Les pages citées sont les pages imprimées, sans compter les feuillets intercalaires.

Les deux versions suivent les **43 questions distinctes** du dossier, dont 30 dans la partie commune et 13 en SIN. Le jour de l’épreuve, le choix entre les parties 3 et 4 ramène le nombre de questions à traiter à **39**. Les mentions répétées sur les documents réponses sont intégrées à la solution correspondante.

## Écarts relevés et corrections apportées

| Repère | Importance | Constat et traitement |
|---|---|---|
| Q1.1 et Q1.5 | Nuance de lecture | Le DT1 situe les deux derniers pics les deuxième et troisième week-ends d’août. Ils encadrent le 15 août. La concomitance des pics et des fortes chaleurs permet de discuter l’exposition aux baignades sans établir la cause de chaque accident. |
| Q2.5 | Majeure | Le texte donne successivement 8,64 m et 9,16 m, puis 365,62 m pour une cote annoncée à 325,62 m. Le plan DT3, p. 13, indique 9,16 m entre 325,18 m et 325,62 m. Le dénivelé de 0,44 m donne 4,80 %. Avec 8,64 m, on obtiendrait 5,09 %, ce qui changerait la conclusion. La mention ultérieure de 4,6 % ne décrit pas la pente calculée de la zone 3. |
| Q2.6 | Arrondi | La source arrondit le périmètre à 1,92 m avant la division et trouve 2,23 tours. Le calcul avec le diamètre de 0,610 m sans arrondi intermédiaire donne 2,24 tours au centième. Le critère reste satisfait. |
| Q3.3 | Complément | L’énoncé demande séparément les actions permanente et climatique. Leurs valeurs avant pondération sont 9,7328 kN et 15,642 kN. La combinaison donne 36,60228 kN. |
| Q3.4 | Arrondi | Avec l’effort imposé de 37 kN et la section de 2 703 mm², le coefficient vaut 17,1677 environ. L’arrondi au dixième est 17,2. La source indique 17,1. La conclusion concerne la limite d’élasticité en compression simple. |
| Q5.1 | Mineure | Le DT5 confirme les dimensions des deux rectangles. Leur somme exacte avec ces cotes vaut 373,6467 m², soit 374 m² à l’unité la plus proche. Les 373 m² de la source correspondent à une troncature. |
| QB.3 et QB.4 | Ambiguïté du DRS2 | La légende du corrigé demande quatre octets. L’énoncé, p. 22, fixe les positions `018F` à `0193` incluses. Le tracé rouge du corrigé, p. 14, englobe `2B` pour le signe puis `32 36 2E 30` pour les quatre caractères `26.0`. La réponse est donc **+26,0 °C** sur cette plage. L’octet `36` visible en `0194` est hors de la plage demandée. |
| QC.1 | Extraction | L’exposant de `256` disparaît dans le texte. Les quatre octets donnent 32 bits, donc 4 294 967 296 possibilités. La comparaison inclut les 10 000 abonnements mentionnés p. 23 de l’énoncé. |
| QD.2 | Majeure pour le code | `INTPUT`, `Else` et `VRAI` sans définition empêchent la compilation en C++ Arduino. Les versions rédigées utilisent `INPUT`, `else` et `HIGH`. Un commentaire du DRS3 de l’énoncé attribue le front montant à la broche 3. Le programme et l’algorigramme placent l’interruption sur A, broche 2, et la lecture de B sur la broche 3. |

## Figures et limites de lecture

- **DT1 à DT3.** Le texte seul ne permet pas de mesurer une place ni de lire les sommets du graphique. Les hauteurs de pics sont données à titre approximatif. Les 28 mm et 19 mm sont les mesures rapportées par la correction au format d’origine. Les dimensions réelles sont donc des estimations à l’échelle 1/180. Le palier de la zone 4 est coté à 2 m dans le sens du trajet. Sa forme sensiblement carrée est une appréciation du plan. La vérification de pente porte sur la seule zone 3.
- **DR1 et DR2.** La mise en page du texte perd des opérateurs et des connexions. Les pages 6, 8 et 9 du PDF de correction confirment la négation sur le seul acquittement, le dernier ET et le sens des branches de la pompe à chaleur. L’adresse `200.128.10.3` en Q4.1 est un choix libre pour le poste de gestion bassin. En QB.1, la capture impose `200.128.10.51`.
- **DRS1 et DRS2.** Le câblage absent du texte a été relu dans le DTS1 et dans le DRS1 corrigé. La résistance de 4,7 kΩ relie DQ au +5 V. Les adresses et les octets de température ont été vérifiés sur les captures du DRS2. Les quatre délais proviennent des horodatages imprimés.
- **QC.2.** Seules les huit cases de données servent à identifier `3D`. Le DTS3 annonce une parité paire, alors que l’oscillogramme montre un bit de contrôle bas après cinq bits à 1. Cette discordance ne modifie pas les données lues. La validité du contrôle de parité ne peut donc pas être affirmée.
- **DRS3 et DRS4.** Le texte ne conserve pas les fronts du codeur ni les flèches des algorigrammes. Le chronogramme est reproduit par quarts de période d’après le tracé de sortie de la p. 15 de la correction. Sa durée absolue n’est pas fournie. Les deux branches d’admission ont été vérifiées à 549 et 550 présents.

## Vérifications croisées

- Les valeurs de référence changent entre les Q5.1 à Q5.4. La Q5.3 emploie 350 m² et 3 kWh par mètre carré et par jour. La Q5.4 impose 1 000 kWh par jour avant application du rendement de 80 %.
- La Q5.5 traite du maintien de la température des bassins. La Q6.4 inclut aussi les locaux. La marge de 520 kW et la puissance disponible imposée de 500 kW à la Q6.6 ont été distinguées. L’énergie calculée est de 12 276 kWh, soit 24,552 h de chauffe à puissance constante.
- Les deux corrigés ont le même ordre de questions et une solution par repère. Le guide comporte 66 indications. Les formules ont été vérifiées avec KaTeX, ainsi que l’unicité des relations dans les blocs.
- Les huit lignes de la table logique, les trois mots du capteur, les quatre délais et les états de B aux fronts de A ont été contrôlés. La syntaxe C++ a été vérifiée avec des déclarations locales des fonctions Arduino. Aucun essai sur matériel ni échange réseau n’a été effectué.
