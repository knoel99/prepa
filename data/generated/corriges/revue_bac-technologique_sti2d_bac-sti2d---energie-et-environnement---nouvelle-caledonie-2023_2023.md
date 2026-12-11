# Revue — Bac technologique STI2D · Énergies et environnement · Nouvelle-Calédonie 2023

## Périmètre

La relecture couvre les 33 questions du sujet 23-2D2IDEENC1, dans l’ordre de l’épreuve. Le fichier `sujet.txt` a été lu en entier, y compris ses documents techniques et ses documents réponses. Le PDF du même sujet, présent dans le dépôt, a servi à lire les figures et à vérifier l’emplacement des cases. Les pages indiquées ci-dessous sont celles de la pagination imprimée sur le sujet.

## Figures et données absentes de l’extraction texte

| Questions | Limite de l’extraction | Lecture vérifiée dans le PDF et méthode retenue |
|---|---|---|
| Q1.2 | Les liaisons du diagramme de contexte manquent. | La figure 1 (p. 3) nomme le biométhane sur la liaison de l’usine de méthanisation vers le camion. |
| Q1.3 et Q1.4 | Les barres graduées du DT3 manquent. Le crédit de production du multiflux figure dans le DR1. | Le DT3 (p. 10) permet d’estimer le transport classique à environ 1,95 million et le transport multiflux à environ 0,42 million d’équivalents-jours. Les totaux du DR1 sont calculés par somme signée, à la précision de la lecture graphique. |
| Q2.3 et Q2.4 | La cote entre sacs orange de la figure 2 manque. | La cote de 1,5 m (p. 5) donne la vitesse minimale par division par 5 s. Le pas de 510 mm et les vitesses des deux modèles figurent au DT5 (p. 11). |
| Q3.1 à Q3.3 | Les liaisons de tri et la table de commandes du DT6 sont fournies en image. | Le DT1 (p. 9) et le DT4 (p. 11) montrent le parcours du sac. Le DT6 (p. 12) donne l’adresse collective `$00`, l’adresse `$30` de la chaîne nº 3 et la donnée `$01` d’ouverture de la trappe orange, appliquées au DR2. |
| Q3.4 à Q3.9 | Le texte conserve la durée du bit. Les niveaux logiques et l’ordre illustré des bits manquent. | La figure 4 (p. 7) donne l’ordre de transmission. Le DR3 (p. 17) donne la suite temporelle `1 0 0 0 1 0 0 0`. Après remise dans l’ordre des poids, elle donne `$11`, fermeture de la trappe orange dans le DT6. Les deux bits à 1 imposent un bit de parité à 0. |
| Q4.1 à Q4.4 | Le tableau de rendement du DT7 et les résultats annuels du DT8 manquent. | Les images du DT7 (p. 13) et du DT8 (p. 14) donnent 15 % pour les modules standard et 48 575 kWh pour l’énergie annuelle en courant alternatif. Le DR4 (p. 18) fixe le rendement de l’onduleur à 96 %. |
| QA.1 à QA.5 | Le texte donne l’origine du biogaz et les valeurs des DRS1 et DRS2. Le tracé des flux est perdu. | Le DTS3 (p. 24) montre l’échangeur sur le circuit de récupération du moteur. Les flèches du DRS1 (p. 29) identifient la chaleur utile vers l’échangeur et les pertes sortant du périmètre du groupe. |
| QA.6 et QA.7 | Le DTS4 et les résultats de simulation du DTS2 manquent. | Le DTS4 (p. 25) donne 706,31 kW en entrée de l’échangeur principal, 95 % d’efficacité et 87,23 kW affectés au digesteur. Le DTS2 (p. 23) indique 389 kW pour le verre double vitrage et 412 kW pour le polycarbonate. |
| QB.1 | Le texte restitue les valeurs tabulées et perd la plupart des noms de mois. | Le DRS4 (p. 30) confirme la suite de janvier à décembre et la température intérieure minimale de 0 °C en janvier. Le tracé demandé se reporte par une horizontale à 28 °C. |
| QB.2 | Les fiches du transmetteur et des indices de protection sont en image. | Le DTS5 (p. 26) donne IP65, la plage de mesure d’humidité et la limite ambiante sans condensation. Le DTS6 (p. 27) permet de décoder les deux chiffres de l’indice. |
| QB.3 et QB.4 | Les seuils figurent dans le texte. Le dessin complet du comparateur, les courbes et le bloc d’hystérésis sont à lire dans le PDF. | Le DRS5 (p. 31) confirme le signe du comparateur. Le DRS6 (p. 32) situe le bloc d’hystérésis en aval immédiat. Les courbes du DTS7 (p. 28) permettent de comparer les amplitudes de température et les fréquences de commutation. |

## Points d’interprétation

- **Q2.2 et Q2.4.** La majoration s’applique à la base de 1 384 sacs annoncée dans l’énoncé. Le quotient calculé avec le volume non arrondi vaut environ 1 375, tandis que l’utilisation de 0,065 m³ et la troncature donnent 1 384. La suite impose 1 800 sacs. Le DT5 valide la cadence par ligne pour le modèle 1. Atteindre 18 remorques au débit minimal demande 9 h de marche effective des cinq lignes.
- **Q3.7 à Q3.9.** La parité paire est vérifiée sur les données et le bit de parité. Elle détecte un nombre impair d’inversions dans ce champ. Les commandes de fermeture ont été comparées au DT6 après conversion de l’octet dans le sens demandé par le DR3.
- **Q4.2 à Q4.4.** Le calcul emploie la production annuelle déjà exprimée côté alternatif. Les 16,3 ans correspondent à un temps de retour simple sur la recette brute au tarif du sujet. L’économie de CO₂ correspond à la substitution en exploitation avec le facteur d’émission fourni.
- **QA.3 à QA.7.** Les 706 kW arrondis des DRS1 et DRS2 servent aux bilans du groupe de cogénération et des filières séparées. Les 706,31 kW du DTS4 servent au calcul de la puissance de l’échangeur. La comparaison finale porte sur la puissance après le prélèvement du digesteur.
- **QB.2.** La température cible et la résistance du boîtier aux jets d’eau sont compatibles avec les spécifications. Le DTS1 annonce 98 % d’humidité relative dans la serre. Le DTS5 spécifie une plage mesurable de 0 à 100 % HR, une ambiance admissible de 0 à 90 % HR sans condensation et une précision spécifiée sur 10 à 90 % HR à 25 °C. Le montage dans l’ambiance annoncée reste à valider.
- **QB.3 à QB.5.** Les signes du DRS5 sont donnés pour le dépassement des seuils et pour le domaine admissible. Avec le réglage à ±1 °C, le DTS7 montre moins de cycles et une température simulée dans la bande demandée. Le scénario de chauffage couvre les conditions extérieures simulées. Une économie liée au réglage demanderait un bilan de puissance et de durée de marche.

## Contrôles

Les résultats numériques ont été recalculés à partir des données de l’énoncé. Les deux versions reprennent la numérotation du sujet et décrivent en Markdown les réponses à porter sur les schémas et chronogrammes.
