# Bac général Terminale — Sciences de l'ingénieur (spécialité) — jour 1 2023 · Revue du corrigé

## Périmètre de la relecture

La relecture couvre les 35 questions de l’épreuve 23-SCIPCJ1ME1, soit les 20 questions sur le TAF35, les 8 sur le volant de badminton et les 7 sur le méthanier. La numérotation des deux exercices de physique recommence à Q1 comme dans l’énoncé. Le fichier `sujet.txt` a été lu en entier. Le `sujet.pdf` du même dossier fournit les figures, les échelles et les repères graphiques mal restitués dans le texte. Les numéros de page ci-dessous sont ceux imprimés sur le sujet.

## Figures et mesures

| Questions | Limite de l’extraction texte | Vérification et traitement |
| --- | --- | --- |
| Q1.1, Q1.2 et Q1.6 | Les bras de levier et le sens du roulis sont portés par la figure 3, et la droite de la figure 4 est perdue dans le texte. | Les vues du PDF (p. 5 et 6) donnent les bras horizontaux de 0,25 m et 0,80 m, le côté aval en vue de derrière, ainsi que les trois points qui définissent la caractéristique de l’inclinomètre. |
| Q1.8 à Q1.10 | Le DR2 textuel omet la géométrie et les positions basses des pivots. | La construction à deux arcs est décrite à partir du DR2 (p. 17). Les longueurs sur la feuille sont voisines de 37,3 mm et 61,5 mm. La course est donc de l’ordre de 480 mm à l’échelle 1:20. Les mesures, et donc la marge sur les 500 mm, dépendent de la précision du tracé et de l’échelle d’impression. |
| Q1.11 et Q1.12 | Le texte conserve les numéros de blocs mais perd l’essentiel du câblage. | Les raccordements des figures 9 à 11 (p. 10 et 11) permettent de retrouver les centres C, I, B, H, A et F et de suivre le signal de position de la liaison vers le dérivateur. |
| Q1.13 et Q1.14 | La figure 12 ne conserve que sa légende dans le texte. | Les plateaux du PDF (p. 12) donnent environ 0,15 m/s et 8 750 N, soit 1,31 kW pour un vérin. La validation du critère de puissance porte sur le régime permanent demandé. |
| Q1.15, Q1.17 et Q1.18 | Le texte du DR3 conserve les rendements, avec des flèches et des cadres dissociés. | Le PDF (p. 18) identifie les sorties des vérins, du moteur de turbine et des chenilles. Les rendements en série donnent 17,2 kW pour la propulsion et 20,2 kW pour la rotation de la turbine. Les calculs de Q1.19 utilisent les valeurs de la figure 14. |
| Q1.20 | Le texte de la figure 15 donne les axes sans associer les points à la consommation. | La lecture sur le PDF (p. 15) donne environ 12 kg/h à 3 000 tr/min. Les 5 h 15 min correspondent au régime de puissance maximale. Les 7 h annoncées sont une autonomie maximale dépendant des conditions d’utilisation. |
| Exercice A, Q1, Q2 et Q6 | La chronophotographie textuelle perd les positions des points et la longueur de l’étalon. | L’annexe (p. 23) permet de mesurer la corde $G_3G_5$ par rapport à l’étalon de 1,0 m. L’estimation centrée donne environ 18 m/s. La longueur de 3,6 cm et les directions des deux flèches sont indiquées pour permettre le tracé sur l’annexe. Le placement des centres des taches limite la précision de la mesure. |
| Exercice A, Q8 | La légende et les trajectoires de la figure 2 sont absentes du texte. | Le PDF (p. 20) montre que le plastique va plus loin horizontalement. L’interprétation en termes de traînée est qualitative et suppose des masses et des vitesses comparables. |
| Exercice B, Q1 et Q4 | Les échanges entre les couches de la figure 1 sont peu lisibles dans le texte. | Le modèle du PDF (p. 21) confirme le sens du transfert vers le GNL et situe les coefficients de convection aux interfaces et les conductivités dans les matériaux. |

## Conventions et renvois du sujet

- **Q1.4, Q1.5 et Q1.7.** Les codes sont calculés à partir des tensions déjà arrondies du DR1, par interpolation entre 0 et 1023 puis arrondi à l’entier le plus proche. Cela reproduit les seuils 681 et 342 imprimés dans le programme et donne 649 pour le seuil de retour de SP1. Appliquer directement la caractéristique idéale aux angles, avant l’arrondi de tension, peut décaler certains codes d’une unité. Le pas angulaire est calculé avec 1 023 intervalles entre les deux codes extrêmes.
- **Q1.7.** Le pseudocode suit les cases du DR1. La boucle de descente se termine à l’activation du capteur de position basse. Le sens des deux chenilles et la condition de fin du pivotement ont été vérifiés avec la vue arrière et le tableau du cahier des charges.
- **Q1.12 et Q1.15.** Le corps du sujet porte un renvoi « DR3 » en marge de Q1.12 et le DR3 imprime « Question 1.16 ». Les cadres du DR3 correspondent à la demande de Q1.15 dans le corps de l’épreuve. Les deux corrigés suivent la numérotation du corps.

## Contrôles de fond

- Le poids exerce un moment stabilisant dans les deux cas de Q1.1. Le plus faible bras de levier en montée explique le plus grand risque.
- La puissance hydraulique nécessaire est obtenue en divisant la puissance utile par le rendement. Avec les quatre branches actives, le diesel doit fournir environ 50,2 kW, pour 53 kW disponibles.
- Les deux comparaisons de l’exercice A ont été refaites. Le modèle sans air donne environ 39 m/s à la date étudiée et la traînée vaut environ 43 fois le poids à la vitesse initiale.
- Pour l’exercice B, l’énergie reçue en une journée est d’environ 34,6 GJ. Elle vaporise près de 160 m³ de GNL liquide. Le rapport au volume initial donne environ 0,13 % par jour, à comparer aux 0,09 % du LNG Endeavour.
