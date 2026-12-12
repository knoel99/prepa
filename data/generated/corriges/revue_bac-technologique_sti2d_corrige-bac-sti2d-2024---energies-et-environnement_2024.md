# Revue — Bac technologique STI2D — Énergies et Environnement 2024

## Périmètre de la relecture

Le fichier demandé, `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-2024---energies-et-environnement_2024/sujet.txt`, contient la **correction de 16 pages** de l’étude de Téléo, référence 24-2D2IDEEME. Il a été lu intégralement, documents réponses compris. La relecture porte sur cette source et sur les deux versions rédigées. Aucune copie de candidat ni aucun rapport de jury ne sert de référence.

Le PDF du même dossier a permis de lire les réponses graphiques. L’énoncé conservé dans `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2024---energies-et-environnement_2024/` (24-2D2IDEEME1, 20 juin 2024) fournit les consignes, les hypothèses et les documents techniques. Les renvois aux pages utilisent la pagination imprimée.

**Les 50 questions sont traitées dans leur ordre d’origine**, dont 29 dans les parties 1 à 5 et 21 dans les parties A à D. Les mentions répétées sur les documents réponses renvoient à ces mêmes questions.

## Écarts vérifiés et corrections apportées

| Question | Nature et importance | Vérification et décision |
|---|---|---|
| 1.1 | Vocabulaire, mineure | Le DT2 donne 65 % puis 63 % pour la voiture, 8 % puis 9 % pour les transports collectifs. Les variations absolues sont exprimées en points de pourcentage. |
| 1.4 | Renvoi, mineure | Le DT4 contient les émissions par passager-kilomètre. La communication de Tisséo est le DT5. Le facteur 30 concerne les émissions unitaires, les trajets ayant des longueurs différentes. |
| 2.3 et 2.7 | Hypothèses, importante | La comparaison du DR1 donne 85,6704 % et 92,15 %. Pour le calcul horaire, l’énoncé p. 6 impose un rendement global de 95 %. Les deux contextes sont distingués afin de ne pas compter deux fois les pertes du variateur. |
| 2.6 | Unité du couple, majeure | La correction p. 3 indique 307 N·m. L’énoncé p. 6 et le DTS1 donnent **307 kN·m**. Un couple en N·m conduirait à une puissance mille fois trop petite. Le calcul avec la vitesse non arrondie donne 917,626 kW, soit 917,6 kW. |
| 2.8 | Indice, mineure | Le DR3 corrigé écrit $E_2$ avec $P_{a1}$ mais emploie la valeur de $P_{a2}$. Les deux versions utilisent la puissance absorbée à vitesse 2 pendant 2 h, soit 1 931,8 kWh. |
| 2.9 | Total et arrondi, mineure | La somme des valeurs affichées sur le DR3 vaut 15 568,35 kWh. La question impose le total de 15 569 kWh. Avec cette donnée, le gain est de 3 631 kWh. Au tarif de 0,075 €/kWh, le produit exact est 272,325 €, soit **272,33 €** au centime. Les 273 € indiqués sur le DR3 correspondent à un arrondi par excès à l’euro. |
| 3.1 et 3.3 | Portée, mineure | Le repérage est déjà rempli. Les quatre rubriques à compléter portent le total à cinq. Le dévers du parking et la pente longitudinale de la rampe sont contrôlés séparément. Les détails absents du profil simplifié restent hors de la conclusion. |
| 4.2 | Inversion de chiffres, mineure | Le préfixe /16 donne 65 534 adresses d’hôtes après retrait du réseau et de la diffusion. La seconde occurrence de la correction, 65 354, est une coquille. |
| 4.3 à 4.6 | Données successives, mineure | La géométrie donne 8,40 m. L’énoncé p. 8 impose ensuite 8,5 m pour le calcul de l’échelle, puis 0,32 cm par pixel pour comparer les 50 pixels obtenus au seuil de 40. |
| 5.5 | Soustraction, mineure | Le DT11 donne pour l’essai 4 en marche 37,7 °C à l’intérieur et 37,5 °C à l’extérieur. L’écart vaut **0,2 °C**. La correction p. 5 annonce 0,3 °C. Seul l’essai 4 satisfait les deux limites, conclusion inchangée. |
| A.1 et A.2 | Repères et portée, mineure | Le DTS1 confirme le couple de motoréducteurs M11 et M12. Le DTS2 montre que les arrivées du réseau desservent aussi les circuits de secours. GE1 est dédié à L1 et GE2 à L2. |
| B.3 et B.4 | Unités, majeure pour la méthode | Le produit d’une puissance en watts par une durée en secondes donne des joules. Les 170 592 J sont convertis en 170,592 kJ avant l’ajout des 6,74 kJ. La valeur finale de 177,332 kJ est confirmée malgré les unités mélangées dans la correction p. 13. |
| B.6 et C.5 | Dimensionnement, point de contrôle | Le minimum garanti de 208 F dépasse de 2 F le besoin de 206 F. En secours, l’arrondi supérieur de 57,225 Ah à 58 Ah précède l’ajout de 9 Ah. Les 125 Ah du parc en série dépassent de 24,5 Ah les 100,5 Ah requis après majoration. |

## Figures et limites de lecture

L’extraction textuelle laisse plusieurs schémas vides ou sans leurs flèches. Les illustrations des PDF locaux ont permis de restituer leur contenu utile sans ajouter de fichiers d’images.

| Support | Questions | Ce que la lecture permet d’établir |
|---|---|---|
| Correction p. 6, DR1 et DR2 | 2.2 et 4.1 | Position des quatre libellés de flux, y compris la sortie adaptée du moteur en prise directe. Les quatre adresses IP proposées sont un exemple d’affectation. |
| Énoncé p. 13 à 15, DT7 à DT9 | 2.4 et 3.1 à 3.3 | Les durées ne se lisent pas à la seconde près. Les intervalles de 550 à 560 s et de 500 à 510 s suivent le DR3 corrigé. Le plan et le profil confirment les emplacements, les altitudes et les cinq longueurs de 1N à 6N. |
| Correction p. 9 et 10, DR5 et DR6 | 5.2 à 5.4 | Sens des flèches aux grilles et aux ventilateurs, huit lignes de vérité et ordre des tests. L’algorigramme est transcrit en pseudo-code, y compris la commande commune d’arrêt de VEX en marche normale. |
| Correction p. 15, DRS1 et DRS2, énoncé p. 31 à 34 | A.3 et B.1 à C.4 | Les états des disjoncteurs, les niveaux de tension, le tronçon de 400 s et les associations de stockage sont lisibles. Les valeurs des récepteurs proviennent du DTS5 dans le mode concerné. |
| Correction p. 16, DRS3, énoncé p. 35 | D.1 à D.3 | Les huit paramètres du panneau et les champs de la batterie ont été vérifiés sur les captures. La fiche indique 50 Wc. Le produit des valeurs arrondies au point de puissance maximale donne 50,75 W. La saisie conserve la puissance nominale de la fiche. |
| Énoncé p. 36, DTS9, correction p. 14 | D.4 et D.5 | La charge vaut 100 % aux deux extrémités du cycle. Le minimum graphique est voisin de 89 %. La baisse lue est proche de 11 points. Les deux versions retiennent pour l’autonomie l’estimation prudente de **12 % par nuit** donnée par la correction. Six nuits identiques sans recharge utilisent alors 72 % de la capacité. |

Les essais de ventilation et la simulation solaire justifient des conclusions pour les configurations et le cycle présentés. Les deux versions distinguent la recharge au cours de la journée simulée de l’extrapolation sur six nuits sans apport solaire.
