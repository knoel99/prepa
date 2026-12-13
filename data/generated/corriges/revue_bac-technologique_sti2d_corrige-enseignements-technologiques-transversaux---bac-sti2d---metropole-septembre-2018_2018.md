# Revue — Bac technologique STI2D — Enseignements technologiques transversaux — Métropole, septembre 2018

## Résumé

Le fichier `sujet.txt` demandé correspond aux huit pages des **éléments de correction 18ET2DMLR3C**. Il donne la réponse à la Q1.1 sur le DR1, après la Q1.5. La rédaction suit l’ordre de l’épreuve, de **Q1.1 à Q1.5** puis de **Q2.1 à Q2.24**. Les deux versions traitent les **29 questions** et les neuf documents réponses.

L’énoncé correspondant, **18ET2DMLR3**, se trouve également dans le dépôt, dans le dossier `data/sources/annales/bac-technologique_sti2d_enseignements-technologiques-transversaux---bac-sti2d---metropole-septembre-2018_2018/`. Son texte, ses documents techniques et ses documents réponses ont permis de vérifier les consignes et de compléter les réponses abrégées. La revue porte sur ces documents et les calculs refaits pour les deux versions.

## Écarts et compléments

| Question | Problème dans la source | Gravité | Correction retenue |
|---|---|---|---|
| Q1.1 et Q1.3 | Le texte extrait mêle les colonnes des DR1 et DR2 et perd l’exposant de la conversion en kilogrammes. | Mineure | Reconstitution des tableaux. Les 32 t comprennent le véhicule. Les 24 t utiles correspondent à 24 000 kg et occupent 80 m³ après compactage. |
| Q1.4 et Q1.5 | La valeur du transport pourrait être interprétée comme une économie due au compactage. | Mineure | Les 5,65 tep mesurent les deux trajets décrits. Le gain démontré porte sur la masse par chargement et le nombre de voyages. |
| Q2.8 | Les éléments de correction décrivent le ET sans en écrire la ligne de résultat. | Mineure | Opération bit à bit explicitée. On retrouve `192.168.150.128`. |
| Q2.9 | La plage d’adresses est donnée, mais la consigne demande aussi une affectation aux trois autres appareils. Le texte aplatit la puissance de deux. | Majeure pour la complétude | Sept bits d’hôte donnent $2^7-2$ adresses utilisables, soit 126. Proposition des terminaisons 202, 203 et 204, distinctes du poste 201. |
| Q2.11 | La source alterne 141,4 h et 141,35 h, puis 35 351,25 Wh et 35 337,5 Wh pour un même projecteur. | Mineure | Calcul sans arrondi intermédiaire à partir des 25,71 jours du DT8. Le total du matériel reste de 293 kWh à l’unité près et le local le plus émissif reste l’espace d’interprétation 2. |
| Q2.16 à Q2.18 | Les puissances d’appoint de 130 et de 150 kW se rapportent à deux étapes différentes. Les durées de marche se recouvrent. | Risque de confusion | Le DR6 donne le complément maximal requis. Le DT12 propose de conserver une chaudière de 150 kW capable de le fournir. La simultanéité de 1 000 h est comptée une seule fois dans les 5 100 h. |
| Q2.17 | Plusieurs totaux annuels du DT12 diffèrent des sommes des postes. | Majeure pour les coûts absolus | Les montants imprimés et recalculés sont distingués. Le choix tient aussi compte des puissances, des travaux, des émissions et du temps de retour fourni. |
| Q2.20 et Q2.21 | La réponse courte situe la flèche et conclut sur le plancher sans détailler toutes les comparaisons du DR8. | Mineure | Tracé de principe et tableau des deux flèches et des contraintes. Le bois classique résiste mais dépasse les deux flèches admissibles de 6,2 et 10,4 mm respectivement. |
| Q2.23 | L’indication « Traction / Compression » ne précise ni le sens des forces ni la sollicitation en service. | Mineure | Schéma du ridoir isolé avec deux forces opposées, de même intensité et de même droite d’action. Le ridoir post-tendu travaille en traction. |

## Contrôles numériques

**Avril, Q2.11 et Q2.12.** Le DT8 retient 25,71 jours. À 5,5 h par jour, chaque appareil fonctionne 141,405 h et dégage 35 351,25 Wh. Les autres matériels totalisent 222 300 Wh. Avec les deux appareils, la somme atteint 293 002,5 Wh au lieu des 292 975 Wh imprimés. Dans l’espace d’interprétation 2, le cumul avec les 278 031 Wh d’éclairage donne 313 382,25 Wh, devant l’administration à 311 126 Wh. Les visiteurs ne sont présents que 5 h par jour, d’où 138 834 Wh dans l’espace 1.

**Chaufferie, Q2.13 à Q2.18.** Les apports internes s’élèvent à 11 954 kWh. Le besoin net du seul musée est de 58 281 kWh. Pour le réseau entier, 535 222 kWh utiles à 81 % de rendement exigent environ 660 768 kWh primaires. Le tableau ci-dessous reprend les dépenses du DT12 en euros HT par an. Le recalcul additionne les combustibles et les frais d’exploitation, de maintenance et d’entretien affichés.

| Proposition | Combustibles | Frais annuels | Total recalculé | Total imprimé |
|---|---:|---:|---:|---:|
| 1 | 21 873 | 7 500 | 29 373 | 26 373 |
| 2 | 18 045 | 7 500 | 25 545 | 22 545 |
| 3 | 83 413 | 6 500 | 89 913 | 86 413 |
| 4 | 15 874 | 4 500 | 20 374 | 20 374 |
| 5 | 27 601 | 9 000 | 36 601 | 27 601 |

Les deux lectures donnent un avantage annuel de **3 828 € HT** à la proposition 2 sur la 1. Le retour de **11,4 ans** est celui du DT12. Le coût de la situation initiale nécessaire pour le recalculer n’est pas fourni. La proposition 4 affiche des dépenses annuelles inférieures, mais le DT11 exclut le fonctionnement de sa chaudière bois seule sous 100 kW.

## Incertitudes et limites de lecture

- **Q1.1, Q1.2 et Q1.5.** Le synoptique et le graphique en étoile ont été vérifiés dans le PDF de l’énoncé. Le profil des fibres est comparé sur neuf axes, sans moyenne arbitraire des indicateurs. Aucun essai chiffré ne permet de comparer les performances nautiques.
- **Q2.1.** La formulation des plages horaires du DT4 pourrait laisser hésiter sur les derniers départs. Les éléments de correction comptent des créneaux complets, soit six le matin et neuf l’après-midi. Les deux versions retiennent cette convention.
- **Q2.4 à Q2.6.** Le texte seul ne restitue ni les bandes du DR3, ni les contours du DR4, ni la position du bloc du DR5. Les PDF locaux permettent de les lire. Les distances de détection sont des lectures graphiques pour un code de 20 mm centré à 70 mm. Le champ du lecteur à 0,2 mm commence à cette limite. À 0,3 mm, il s’étend approximativement de 40 à 190 mm.
- **Q2.15 et Q2.16.** Les hachures de la monotone disparaissent dans l’extraction. Les seuils et les durées lus sur le DT11 ont été rapprochés du DR6 et des éléments de correction. Les heures sont classées par demande décroissante, sans calendrier de mise en marche.
- **Q2.19 à Q2.24.** Les coupes et les tracés des DT13 et DT16 et des DR7 à DR9 ont été contrôlés sur le PDF. Les dessins en texte sont des schémas de principe sans échelle. Aucune surface de salle, intensité de traction ou valeur de contre-flèche absente du dossier n’a été supposée.
