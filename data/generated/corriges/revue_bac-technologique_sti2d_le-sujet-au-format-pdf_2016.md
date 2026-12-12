# Bac technologique STI2D — Le sujet au format pdf 2016 · Revue

## Périmètre de la relecture

Les deux corrigés ont été rédigés directement à partir du sujet **16ET2DMLR3**, « Centrale biomasse ». La relecture porte sur les réponses, les documents techniques DT1 à DT12 et les reports à effectuer sur DR1 à DR3. Les 24 pages de `sujet.txt` ont été lues intégralement. Les figures absentes ou incomplètes dans cette extraction ont été vérifiées sur le `sujet.pdf` du même dossier.

Le brut et le guidé traitent **30 questions**, de Q1.1 à Q1.22 puis de Q2.1 à Q2.8, dans l’ordre. Les trois conclusions demandées en Q1.9, Q1.22 et Q2.8 comportent chacune cinq lignes. Aucune copie antérieure ni aucun barème officiel n’a servi de référence.

## Écarts du dossier et décisions de correction

| Question | Nature et incidence | Traitement retenu |
|---|---|---|
| Q1.3 | Exemple arrondi, incidence mineure | Le DT1 indique « plus de 47 000 véhicules » pour 90 000 t. Le calcul direct avec 127 g/km et 15 000 km donne 1,905 t par véhicule, soit 29 921 véhicules pour 57 000 t. |
| Q1.5 | Libellé des pertes, ambiguïté mineure | Le DR1 demande une case par machine. On identifie les pertes thermiques à la chaudière et on précise pour l’alternateur les échauffements électriques et les frottements mécaniques. Le dossier ne chiffre pas leur répartition. |
| Q1.7 à Q1.9 | **Incohérence numérique ayant une incidence sur le rendement** | En appliquant la formule de la page 5 aux puissances du DT2, on obtient 84,44 %. Les sorties du DR1 totalisent 43 605 kW pour une entrée de 51 300 kW, soit exactement 85 %. L’écart de 0,56 point subsiste en reprenant la puissance non arrondie de Q1.6. La réponse à Q1.7 suit la formule imposée. La comparaison à productions identiques suit le DR1. |
| Q1.19 | Interprétation de la capture, sans incidence sur les adresses | Le sujet attribue la trame à la caméra. L’octet de protocole `11` en hexadécimal et le port source `00 35` correspondent à UDP et au port 53. La trame présente les caractéristiques d’une réponse DNS. Elle permet de relever les IP, mais ne démontre pas à elle seule le transport de vidéo H.264. L’association à la cellule provient du DR2. |
| Q1.21 | Convention de vocabulaire, incidence sur l’expression du résultat | Les deux versions indiquent le sens de chaque rapport. Le facteur est de 36,864, la part conservée de 2,71 % et la réduction de 97,29 %. |
| Q2.3 | Renvoi documentaire erroné et précision d’affichage, incidence mineure | La marge de la page 9 renvoie au DT8, consacré au réseau. La consigne désigne bien le diagramme du DT11. Avec le DR3, on calcule 109,35 et 173,925 kN/m. Le DT11 affiche 109,3 et 173,9 kN/m. Les valeurs calculées et lues sont distinguées. |
| Q2.4 à Q2.6 | Changement de données, incidence sur les efforts | Le saut en N2 donne 907,9 kN. La page 10 impose ensuite 910 kN et 136 kN. Prendre exactement 15 % de 910 kN donnerait 136,5 kN. La valeur prescrite de 136 kN permet de retrouver le moment demandé. Les 1 130 kN pondérés de Q2.6 incluent déjà la semelle. |

## Figures et documents réponses

- **DT2 et DR1, pages 12 et 23.** Les flèches du PDF confirment le rôle de la turbine et de l’échangeur. Les cinq cases de Q1.5 et les trois puissances à inscrire en Q1.8 sont identifiées par emplacement.
- **DT3, page 13, Q1.12 à Q1.14.** Les deux cotes de 6 cm et le contour grisé manquent dans le texte. Le comptage sur la coupe donne environ 12,5 carreaux, soit 0,045 m². C’est la principale **limite de précision graphique**. Avec 12 à 13 carreaux et la vitesse imposée de 1 m/s, la capacité varierait de 155,52 à 168,48 m³/h. Dans les deux cas, elle dépasse les 108 m³/h du chargeur et les 90 m³/h consommés.
- **DT5 et DT6, pages 15 et 16.** Les courbes et les positions des commutateurs sont illisibles dans le texte seul. Le spectre 2 présente le pic à 4,3 µm et les deux minima voisins. Les commutateurs fermés sont les numéros 1, 3, 4, 6 et 7. Leur somme pondérée donne l’adresse LON 109.
- **DT7 à DT9, DT12 et DR2, pages 17 à 19, 22 et 24.** Le dôme surveille le stockage extérieur. Les trois caméras fixes du hall sont repérées sur le DR2. La source `C8 C8 28 0A` correspond à `200.200.40.10/24`, dans la cellule 3 à gauche. Le poste `200.200.40.1/24` appartient au même sous-réseau. Le plan du DT12 permet de comparer la distance à la portée du cuivre sans fixer de longueur exacte de câble.
- **DT10, DT11 et DR3, pages 20, 21 et 24.** Le PDF restitue les cotes, les ordonnées du diagramme et les contraintes des deux cas. Le croquis en texte donne les limites des hachures et les couleurs à reporter. La zone de P2 traverse la limite entre les deux machines. Les cotes du poteau incluent 300 mm sous le niveau zéro, d’où la hauteur de 4,60 m.

## Contrôles croisés

- Les filières séparées absorbent environ 55 672 kW. L’économie de 4 372 kW représente 7,85 % de cette référence.
- Les 640 × 480 pixels codés sur 24 bits à 30 images par seconde exigent 221,184 Mbit/s avant compression. La limite locale est celle du lien cuivre de la caméra.
- Les trois réactions du DT11 totalisent 1 438,6 kN, contre 1 438,35 kN en intégrant les deux charges linéiques affichées sur 6 m et 4,5 m. L’écart de 0,25 kN est compatible avec la précision des données.
- Le poids de P2 est de 56,35 kN et l’effort vertical non pondéré en pied de 966,35 kN. La semelle de 3 m respecte la portance en charge centrée. Sous moment, les maxima lus sont de 0,264 MPa pour 3 m et 0,133 MPa pour 4 m. Seul le second cas respecte la limite de 0,15 MPa.

**Aucune question ne reste sans réponse.** Les reports sur les documents réponses sont fournis dans les deux corrigés sous forme de tableaux, de consignes de localisation et d’un croquis coté. Le PDF source est resté intact.
