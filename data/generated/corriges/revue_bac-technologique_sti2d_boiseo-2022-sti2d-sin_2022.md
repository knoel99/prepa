# Revue — Bac technologique STI2D · Boiséo · SIN 2022

## Périmètre

Relecture des deux corrigés à partir de l’intégralité de `sujet.txt` et des figures de `sujet.pdf` dans le dépôt. Les 43 questions sont couvertes, y compris celles des parties 3 et 4. Les corrigés rappellent le choix d’une seule de ces deux parties le jour de l’épreuve.

## Limites de l’extraction

| Questions | Données récupérées dans le PDF local |
| --- | --- |
| Q1.1 à Q1.4 | Les annotations des pics et la période de canicule dans le DT1 (p. 11), ainsi que les effectifs, les exigences du diagramme SysML et les liens entre eux dans le DT2 (p. 12). Une association temporelle avec les week-ends et la canicule est observable. Les causes individuelles des noyades restent inconnues. |
| Q2.1 à Q2.6 | Le marquage des places, la signalisation verticale et les cotes du cheminement ont été lus dans le plan du DT3 (p. 13). La longueur du pédiluve a été confirmée sur la figure p. 5. Les dimensions de Q2.3 restent des mesures approximatives. Les valeurs annoncées correspondent au plan à la taille de sa page d’origine et varient légèrement selon le bord du trait mesuré. |
| Q4.1 à Q4.4 et Q5.5 | Les adresses déjà affectées et la barre de négation au-dessus de `AA` ont été vérifiées sur le DR1 (p. 17). Le test prérempli et le placement des branches ont été relus dans le DR2 (p. 18). |
| Q5.1, Q5.2 et Q6.1 | Les cotes de la terrasse 2 ont été lues sur le DT5 (p. 15), la moyenne annuelle sur le DT6 (p. 16) et les sources d’énergie sur le DT2 (p. 12). Pour l’électricité, le caractère renouvelable dépend de sa production. Le diagramme ne précise pas l’origine de l’électricité consommée. |
| QA.2 à QA.4 et QB.1 à QB.4 | Le câblage et le tableau ont été vérifiés sur le DRS1 (p. 29). Les horodatages proviennent de la capture p. 21. Les adresses MAC et IP et le champ ASCII proviennent du DRS2 (p. 30). Les valeurs du DTS2 illustrent la méthode de localisation des champs. |
| QC.2 et QD.1 à QD.3 | Les niveaux de l’oscillogramme RFID (p. 23), le sens du déphasage (p. 24 et p. 31), les branches de comptage (p. 25) et les emplacements du DRS4 (p. 32) ont été relevés sur les figures. Les schémas de réponse sont rendus par des tableaux, des descriptions ou un schéma en texte. |

## Écarts et décisions de correction

| Repère | Point relevé et traitement |
| --- | --- |
| Q1.3 et QC.1, QD.3 | Le DT2 donne **700 personnes** pour l’affluence à utiliser dans la grille ERP. Le spécifique fixe **550 personnes** pour l’identification et le contrôle des admissions. Chaque valeur est employée dans le contexte qui la prescrit. |
| Q1.4 | Le choix de classement est justifié pour les huit exigences directement rattachées à « Bassin de vie ». En particulier, le DT2 relie l’implantation locale à la baisse des trajets en bus et l’exigence sanitaire à la réduction de l’impact énergétique. Ces deux exigences ont aussi des effets sociaux. |
| Q3.4 | La conclusion porte sur la contrainte de compression rapportée à la limite élastique, avec les 37 kN imposés. Le calcul de résistance demandé ne comprend pas de vérification de flambement. |
| Q4.2 | Le nombre de places d’adressage restantes est calculé sur le DR1. Ses huit équipements comprennent le serveur et l’interface locale du routeur. La partie spécifique décrit un autre schéma simplifié du réseau, centré sur le capteur de température. |
| Q5.1 à Q5.4 et Q6.6 | Les cotes du DT5 donnent une surface totale d’environ **374 m²**. La Q5.3 prescrit **350 m²** et **3 kWh·m⁻²·jour⁻¹**. La Q5.4 prescrit **1 000 kWh·jour⁻¹**. La Q6.6 fixe **500 kW disponibles** pour la durée de chauffe. |
| Q5.5 et Q6.4 | Le DR2 réserve le gaz à la mise en chauffe initiale des bassins. La Q6.4 demande le complément fourni par la chaudière dans le bilan nominal de son propre scénario, qui inclut aussi le chauffage des locaux. |
| QA.3 et QA.4 | La formule imprimée sur le DRS1 convient aux trois températures positives du tableau. Le guidé rappelle le décodage en complément à deux pour un mot négatif et la nécessité de conserver la partie fractionnaire lors de la division. |
| QB.3 et QB.4 | La plage explicite `18F` à `193` donne `+26.0`, en accord avec l’illustration de l’écran p. 21. La trame du DRS2 contient encore l’octet `36` à l’adresse `194`, juste avant l’espace et l’unité. Le champ HTML complet écrit `+26.06`. Les deux lectures sont signalées. |
| QC.2 | Les huit créneaux de données donnent `0011 1101` dans l’ordre usuel, soit `3D`. Le bit de contrôle vaut 0 alors que les données comportent cinq bits à 1. Ce total impair contredit la mention « parité paire » du DTS3. L’identification de l’octet repose sur les huit créneaux de données. |
| QD.2 | Le corrigé rétablit `INPUT` à la place de `INTPUT` dans le DRS3. L’interruption est déclenchée par la voie A sur la broche 2. La broche 3, citée dans un commentaire comme source du déclenchement, est l’entrée de la voie B interrogée par l’interruption. |
