# Revue du corrigé — Bac technologique STI2D, oral de contrôle 2023-22-EE

## Périmètre de la relecture

Les deux versions ont été relues sur les dix questions et les documents DTR1 à DTR9 du sujet. La rédaction part de la lecture intégrale de l’extraction texte. Le PDF local du même sujet permet de vérifier les éléments graphiques des figures 6 à 8. [Extraction texte](../../../../sources/annales/bac-technologique_sti2d_2023-ee---avion-electrique-a-decollage-et-atterrissage-vertical_2023/sujet.txt) · [Sujet PDF](../../../../sources/annales/bac-technologique_sti2d_2023-ee---avion-electrique-a-decollage-et-atterrissage-vertical_2023/sujet.pdf)

## Limites de l’extraction et vérification des figures

| Questions | Données accessibles dans le texte | Vérification dans le PDF du dépôt |
| --- | --- | --- |
| Q5 | Le DTR4 donne les débits moyens des réseaux. La valeur de l’exigence vidéo dépend de la figure du DTR5, absente de l’extraction. | Page 7, figure 6, exigence 3.1.3. Le débit demandé est de 38 Mbit/s. La conclusion compare ce seuil aux 25 Mbit/s de la 4G ordinaire et aux 75 Mbit/s de la 4G LTE Advanced. |
| Q6 | Les trois expressions et les lettres A, B et C figurent dans l’extraction. L’association s’établit par les grandeurs d’entrée et de sortie du schéma. | Page 8, figure 7. A calcule la surface, B convertit la vitesse de rotation et C calcule le couple. Le signal de diamètre est indiqué en millimètres, d’où la conversion en mètres pour le calcul de surface. |
| Q7, puis Q9 et Q10 | Le tableau 3 renseigne les puissances du cas 1. Pour le cas 2, le rendement et l’autonomie restent calculables en fonction des deux ordonnées demandées. | Page 9, figure 8. Les plateaux du cas 2 sont à environ 6 850 W en sortie du moteur et 8 250 W en sortie de la batterie par moteur. Ces lectures sont approchées et leur précision se transmet au rendement et à l’autonomie. |

Les figures 1 à 5 illustrent la présentation, le fonctionnement, les phases du vol et les moteurs coaxiaux. Les données nécessaires aux Q1 à Q4 sont lisibles dans les paragraphes du sujet et dans le tableau 1.

## Points de calcul relus

- **Q2 à Q4** — La masse à charge maximale vaut 480 kg et conduit à une sustentation de 4 708,8 N. La valeur de 4 800 N est imposée pour le calcul de puissance, de même que la surface de 2 m². La comparaison à 19 kW porte sur un moteur en vol stationnaire dans le modèle donné.
- **Q7** — Le rapport entre environ 6 850 W et 8 250 W donne un rendement voisin de 0,83. Le tableau 3 fournit 0,85 pour le cas 1.
- **Q8 et Q9** — Les deux cas partagent le même budget d’énergie de 11,52 kWh pour le retour. La somme des huit puissances du cas 2 donne environ 66 kW. Le tableau 4 donne 46 399 W dans le cas 1, valeur cohérente avec huit fois la puissance de 5 800 W arrondie au tableau 3.
- **Q9 et Q10** — Avec la lecture retenue, la durée du cas 2 est d’environ 10,47 min. L’écriture `00:10` suit l’arrondi à la minute la plus proche, cohérent avec les 15 min du cas 1 issues d’une durée de 14,90 min. Comme le résultat du cas 2 est proche de 10,5 min, un arrondi précoce de la puissance lue peut faire changer la minute affichée. La conclusion de la Q10 s’appuie sur la durée approchée avant arrondi.
