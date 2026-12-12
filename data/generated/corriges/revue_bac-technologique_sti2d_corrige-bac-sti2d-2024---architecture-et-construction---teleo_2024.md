# Bac technologique STI2D — Architecture et Construction — Téléo 2024 · Revue

## Périmètre de la relecture

Le fichier `sujet.txt` du dossier `bac-technologique_sti2d_corrige-bac-sti2d-2024---architecture-et-construction---teleo_2024` contient les 16 pages de la **correction 24-2D2IDACME**. Il a été lu intégralement, y compris les documents réponses. La revue porte sur cette correction et sur la cohérence des deux rédactions proposées.

Le PDF du même dossier restitue les dessins absents de l’extraction. L’énoncé **24-2D2IDACME1** du 20 juin 2024, conservé dans le dossier voisin `bac-technologique_sti2d_bac-sti2d-2024---architecture-et-construction---teleo_2024`, a permis de contrôler les consignes, les hypothèses et les documents techniques. Les renvois ci-dessous utilisent les numéros imprimés sur les pages.

Les deux versions suivent **43 questions**, dont 29 communes (5, 10, 3, 6 et 5 questions) et 14 spécifiques (4, 3 et 7 questions). Les résultats à porter sur les six DR et les deux DRS figurent dans les solutions correspondantes.

## Écarts vérifiés et corrections apportées

| Repère | Nature et gravité | Décision de rédaction |
|---|---|---|
| 1.1 | Unité de variation, mineure | DT2 donne 65 % puis 63 % pour la voiture et 8 % puis 9 % pour les transports en commun. Les variations sont exprimées en points de pourcentage. |
| 1.4 | Renvoi documentaire, mineure | Le comparatif chiffré est dans DT4 et la communication de Tisséo dans DT5. Le facteur 30 concerne les émissions par passager-kilomètre. |
| 2.3 et 2.7 | Changement d’hypothèse, incidence sur toute la chaîne de calcul | DR1 conduit à 85,67 % et 92,15 % pour la comparaison des deux entraînements. La page 6/37 impose ensuite 95 % pour l’ensemble variateur-moteur. Ce rendement est appliqué une seule fois. |
| 2.6 | Erreur d’unité, majeure | La correction indique 307 N·m. Le couple donné page 6/37 est de 307 kN·m. Le calcul avec la vitesse angulaire non arrondie donne 917,626 kW, soit 917,6 kW. Le couple imprimé dans la correction donnerait une puissance mille fois plus faible. |
| 2.8 | Indice erroné, mineure | La formule du DR3 corrigé porte l’indice 1 pour la puissance. La durée de 2 h doit multiplier la puissance absorbée à la vitesse 2. Le résultat de 1 931,8 kWh est conservé. |
| 2.9 | Total de référence et arrondi monétaire, mineurs | Les valeurs affichées du DR3 totalisent 15 568,35 kWh. La comparaison demandée fixe expressément 15 569 kWh et 19 200 kWh. L’économie de 3 631 kWh à 0,075 € donne 272,325 €, arrondis à 272,33 € au centime. Les 273 € du corrigé fourni dépassent aussi l’arrondi à l’euro le plus proche. |
| 4.2 | Transposition de chiffres, mineure | Le nombre d’hôtes passe de 65 534 à 65 354 dans la comparaison imprimée. Le calcul sur 16 bits d’hôte donne bien 65 534 adresses utilisables, une fois retirées les deux adresses réservées. |
| 4.3 et 4.4 | Valeur imposée pour la suite | La construction trigonométrique donne 8,40 m. La page 8/37 fixe ensuite 8,5 m pour le calcul de la largeur par pixel, puis 0,32 cm par pixel pour la question 4.6. |
| 5.5 | Soustraction erronée, mineure | À l’essai 4 en marche, 37,7 °C moins 37,5 °C donne 0,2 °C. La correction porte 0,3 °C. Les quatre essais sont détaillés séparément. L’essai 4 reste le seul à satisfaire les deux seuils. |
| A.2 | Maximum omis et précision graphique limitée | La question demande les deux niveaux extrêmes. La correction mentionne seulement le niveau bas de 500 lx et accepte aussi 550 lx. Les deux versions donnent les courbes extrêmes cotées du DTS2, de 500 à 600 lx. La limite de cette lecture est explicitée ci-dessous. |
| B.2 et B.3 | Portée de la conclusion | La valeur de 0,125 W·m⁻²·K⁻¹ pour la toiture est une recommandation des fabricants dans DTS3. Le garage-atelier respecte de peu les deux maxima du DTS4. Aucune conclusion générale sur des critères absents du dossier n’est ajoutée. |
| C.1 et C.5 | Incohérence des charges de service, significative pour le calcul de la marge | Les charges ELU du DRS2 sont retrouvées à partir des lignes arrondies du tableau. Les valeurs ELS du dessin diffèrent de leur recomposition. Le calcul principal de C.5 utilise les deux intensités inscrites au droit de A. |
| C.5 et C.7 | Troncature et interprétation, mineures pour le verdict | Le quotient de 4,169 par 3,069 vaut environ 1,3584. La marge est donc de 35,8 %. La correction tronque le quotient à 1,35 et annonce 35 %. Dans les deux cas, la cible usuelle de 50 % reste supérieure. Les contrôles de résistance et de déformation sont distingués de cet objectif. |

## Vérification des figures et limites de lecture

- **DT7 et DR3, question 2.4.** Les deux courbes de la page 13/37 permettent de situer les arrivées entre 550 et 560 s, puis entre 500 et 510 s. La colonne préremplie du DR3 indique 560 s pour la première vitesse. Les solutions conservent des intervalles de lecture sans attribuer de précision à la seconde au tracé.
- **DT8 et DT9, questions 3.1 à 3.3.** Les dix emplacements groupés et la place distincte de l’arrêt minute sont repérables sur le plan. Les cinq longueurs entre 1N et 6N totalisent 32,070 m. La pente moyenne ne permet pas de contrôler la présence de ressauts ni la hauteur des garde-corps.
- **DR1, DR5 et DR6, questions 2.2, 5.2 à 5.4.** Les pages 6, 9 et 10 du PDF de correction rendent lisibles les raccordements, les flèches et les tests absents ou incomplets en texte. Les tableaux précisent l’emplacement des flux. Le pseudo-code conserve la commande commune d’arrêt de VEX en marche normale et la boucle de retour. Les huit combinaisons des trois entrées sont reprises.
- **DTS1 et DTS2, questions A.1 et A.2.** La zone B et les courbes cotées 500, 550 et 600 lx sont lisibles aux pages 28 et 29 du sujet. Les courbes d’égal éclairement ne donnent ni les extrema ponctuels exacts ni une moyenne numérique. Le constat sur l’éclairement reste graphique. L’uniformité de 0,759 est, elle, explicitement donnée pour le plan utile.
- **DTS4, question B.3.** Le graphique de la page 31/37 indique 239,4 sur un maximum de 240 pour Bbio et 287,3 sur 290 pour Cep. Les deux principaux postes sont le chauffage (46 %) et les auxiliaires de ventilation (24 %). Les cinq parts affichées totalisent 99 % du fait des arrondis.
- **DRS2, DTS7 et DTS8, questions C.1 à C.7.** La page 16 du PDF de correction contient le dessin complet qui disparaît dans le texte. Le module plastique de l’IPE 140, les moments et la flèche sont contrôlés sur les pages 34 et 35 du sujet. Les 17 mm prescrits en C.7 constituent la limite de projet pour l’écoulement des eaux.

## Contrôle particulier du DRS2

Les charges ci-dessous sont en kN·m⁻¹. Les additions utilisent les valeurs arrondies au millième qui figurent sur la feuille de réponse.

| Zone | Charges permanentes | Neige | ELU calculé | ELS calculé | ELS inscrit |
|---|---:|---:|---:|---:|---:|
| Rives gravillonnées | 2,319 | 0,692 | 4,169 | 3,011 | 3,069 |
| Centre végétalisé | 3,145 | 0,692 | 5,284 | 3,837 | 3,832 |

La différence en rive dépasse ce qu’expliqueraient les arrondis du tableau. La valeur de 3,069 kN·m⁻¹ apparaît à la fois sur le DRS2 de l’énoncé et sur celui de la correction. Elle est utilisée en C.5 pour respecter le renvoi au schéma. Le guide indique aussi la marge obtenue avec 3,011 kN·m⁻¹, environ 38,5 %. **Le choix entre ces deux lectures ne change aucune des trois conclusions de C.7.**
