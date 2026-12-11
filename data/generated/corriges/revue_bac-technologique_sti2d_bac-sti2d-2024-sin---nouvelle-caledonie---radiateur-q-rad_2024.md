# Revue des corrigés — Bac STI2D 2024 SIN - Nouvelle-Calédonie - Radiateur Q-RAD

## Périmètre

Rédaction originale et relecture du sujet `24-2D2IDSINNC1`, session 2024. La version `sujet.txt` a été lue en entier et le PDF du même dossier a servi à consulter les graphiques, diagrammes et documents réponses. Les quatre séquences Q1.1 à Q1.5, Q2.1 à Q2.11, QA.1 à QA.7 et QB.1 à QB.6 sont traitées dans les deux versions, soit **29 questions**. La revue indique les points de lecture et les conventions qui affectent les réponses.

## Figures absentes ou partielles dans le texte

| Questions | Document et limite du texte | Traitement dans les corrigés |
| --- | --- | --- |
| Q1.3 et Q1.4 | Les diagrammes des DT1.3 et DT1.4 sont des figures. L’extraction du DR1.2 donne les noms des fonctions, avec une position des cases difficile à interpréter. | Vérification du trajet de la puissance sur le PDF, puis transcription des composants et de la nature des quatre flux du DR1.2. |
| Q2.1 et Q2.2 | Les variables du bloc de simulation du DT1.5 figurent dans une capture. | Relevé des champs du mur 2 et de l’emplacement des deux valeurs à saisir pour la fenêtre. La conductivité de la fenêtre reste renseignée par `coef_cond`, comme dans le DR1.3. |
| Q2.3 et Q2.5 | Le DT1.7 et les courbes du DR1.5 manquent dans l’extraction texte. Le DR1.5 y conserve seulement les deux colonnes d’exemple. | Lecture des courbes du PDF. Les températures et heures entre graduations sont approchées. Sur le DT1.7, la ligne de consigne se lit autour de 19 °C, tandis que le besoin annoncé dans le texte est de 19,5 °C. Le palier final du DR1.5 est prolongé jusqu’à 11 h comme demandé. |
| Q2.4 | Les libellés des losanges et les cases d’affectation du DR1.4 figurent dans un schéma. | Reconstitution des branches en suivant les sorties « oui » et « non » du PDF. |
| Q2.9 et Q2.10 | Le DT1.9 donne des cartouches de familles sur des axes logarithmiques. Celui du cuivre commence juste à gauche de la graduation 10 €/kg et s’étend au-delà. | Les alliages d’aluminium, de magnésium et de cuivre sont les trois familles visées par le filtre du sujet. La proximité de la borne laisse le prix précis d’un alliage de cuivre indéterminé. Le calcul d’impact reprend les valeurs tabulées du DT1.10. |
| QA.1, QA.4 et QA.5 | Le DTS1 est graphique. Le texte du DTS2 restitue les champs mais perd une partie de leur disposition. | Contrôle des multiplicités, de la fréquence maximale et de l’inclusion de l’en-tête IP dans les données encapsulées à partir du PDF. |
| QB.1 à QB.4 | Les tableaux des DTS4 à DTS8, le schéma du DRS3 et le programme du DRS4 sont dans des figures. | Relevé des seuils, des références des capteurs, des brochages et des propriétés de l’interface dans le PDF. Câblage et blocs d’affichage donnés en tableaux. |
| QB.5 et QB.6 | Le signal du DTS9 est absent du texte. | Lecture du tracé dans le PDF. Après Start, les huit bits utiles sont `1 1 0 0 0 0 0 0` dans l’ordre temporel, soit l’octet `0x03`. La parité et l’arrêt sont à part. |

## Conventions et écarts dans l’énoncé

| Question | Point à contrôler | Choix retenu |
| --- | --- | --- |
| Q1.2 | Le signe du critère « Puissance » dépend de la grandeur privilégiée. Le remboursement de l’électricité et l’économie d’énergie décrivent deux effets différents. | Les signes de puissance comparent la capacité maximale de chauffe. Les signes d’économie reposent sur la récupération de chaleur pour le service combiné calcul et chauffage. Les plages de surface sont comparées par leurs milieux. |
| Q2.4 et Q2.5 | La dernière ligne du tableau de Q2.4 ajoute une condition de température ambiante supérieure à la consigne. Le dernier « non » du DR1.4 couvre l’ensemble des écarts inférieurs ou égaux à 0,5 °C. | Le corrigé suit la branche complète du DR1.4 et applique 40 % sur cet ensemble. À 8 h, la lecture arrondie de 19,0 °C place l’écart à la borne de 0,5 °C. Une lecture légèrement inférieure de la température ambiante donne encore 60 %, jusqu’au franchissement vers 8 h. |
| Q2.7 | Le sous-réseau du parc est décrit par le préfixe `192.168.23`. L’adresse source de la trame d’exemple contient un troisième octet `00`. | Les adresses réservées se calculent pour le sous-réseau du parc. Les octets de l’adresse d’exemple se convertissent tels qu’imprimés. |
| QA.1 et QA.2 | Le débit de traitement est donné à pleine fréquence. | Le remplissage du DRS1 utilise le modèle de proportionnalité à la fréquence implicite dans la question. Pour le minimum journalier, le palier haut est pris à 60 %. |
| QA.4 et QA.5 | Le DTS2 place 1 500 octets utiles après un en-tête IP de 24 octets. L’intervalle entre trames vaut le temps d’émission de 12 octets. | Calcul de l’occupation totale selon ce découpage, 1 562 octets équivalents, et du débit utile avec les 12 000 bits de données utiles. |
| QA.6 et QA.7 | La formulation « traiter et renvoyer au moins 55 To » peut viser le volume entrant traité ou le volume de retour. A.6 dimensionne une liaison de radiateur. | Conclusion positive pour le traitement de 55 To entrants et le renvoi de leurs résultats si le réseau agrégé suit. Au régime minimal, le retour représente environ 41,13 To par jour. Le débit cumulé côté serveur reste une condition à vérifier pour le parc. |
| QB.2 et QB.4 | Le DTS4 sert à délimiter la plage du capteur. Le DTS8 fixe d’autres bornes pour les couleurs de l’application. | Choix du capteur selon le seuil de danger fourni par le DTS4 et classement des mesures selon le DTS8. |
| QB.4 | Le cadre de gauche du DRS4 a une syntaxe à accolades, deux écritures séparées et des tests stricts à 50 ppb et 500 ppm. Le DTS8 inclut ces bornes dans le jaune et l’énoncé demande un état combiné. | Les six cases du cadre sont données dans l’ordre. La transcription Python applique les bornes du DTS8, arbitre d’abord entre les deux niveaux et transmet un octet entier correspondant à la couleur la plus sévère. |

## Points de cohérence vérifiés

- L’énergie de calcul vaut 2 125 kWh par radiateur pour 5 000 heures à 425 W. Le champ de consommation du DT1.8 donne 1 890 impulsions, soit 6,3 kWh par jour et 37 % de gain.
- L’impact du dissipateur dépend de la masse à volume constant. Les trois valeurs obtenues classent les alliages dans l’ordre aluminium, magnésium, cuivre.
- Les tailles de trame et les unités de débit donnent 43,2 Go de capacité utile en une heure, à comparer aux 40,8 Go d’échanges à pleine fréquence pour un radiateur.
- Les états de l’application concordent avec le classement transmis. La lecture de l’octet du DTS9 donne l’état rouge.
