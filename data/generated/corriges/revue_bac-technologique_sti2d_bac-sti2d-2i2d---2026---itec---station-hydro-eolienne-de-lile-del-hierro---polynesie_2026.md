# Revue du corrigé — Bac STI2D-2I2D ITEC, Polynésie 2026

## Périmètre

La revue porte sur les 30 questions des deux versions, soit 20 pour la partie commune et 10 pour la partie spécifique. Le texte intégral a servi à relever les consignes, la numérotation et les données transcrites. Les figures et les tableaux incorporés en image ont été lus dans le PDF du dépôt. Les numéros de page ci-dessous sont ceux qu’imprime le sujet. [Sujet en texte](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d---2026---itec---station-hydro-eolienne-de-lile-del-hierro---polynesie_2026/sujet.txt) · [Sujet en PDF](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d---2026---itec---station-hydro-eolienne-de-lile-del-hierro---polynesie_2026/sujet.pdf)

## Annexes absentes ou incomplètes dans le texte

| Questions | Limite de l’extraction et donnée vérifiée dans le PDF |
| --- | --- |
| Q1.1 à Q1.3 | DT1 à DT3, p. 10 à 12. Les identifiants, le besoin agricole de 350 000 m³, le volume prévu de 556 000 m³ et les deux distances mesurées de 264,19 m et 113,78 m sont des lectures d’annexes. Le volume construit est estimé par le modèle rectangulaire demandé. |
| Q2.1 à Q2.3, Q2.5 | DR1, p. 16, et DT2, p. 11. Le schéma du DR1 fixe l’ordre des fonctions et des flux. Le DT2 fournit les altitudes de 714 m et 54 m, la capacité de 150 000 m³ du bassin inférieur et les quatre turbines de 2,83 MW. |
| Q3.1 à Q3.4 | DT4 et DT5, p. 13, et DT1, p. 10. Les extrema sont lus séparément sur chaque année du graphique. Les productions et les totaux sont repris du tableau. Les seuils de 80 % et de 17 500 tonnes viennent des exigences 1.3.1 et 1.1.1. |
| Q5.1 à Q5.4 | DT8 et DT9, p. 15, et DT1, p. 10. Le schéma réseau identifie l’interface exploitant et son préfixe. L’exigence 1.5.1 fixe la capacité à prévoir pour 2 500 machines. La température découle de la droite d’étalonnage. |
| QA.1 à QA.4 | DTS1 à DTS4, p. 22 à 24, et DRS1, p. 27. Les articulations, les positions de calage, les dimensions du mécanisme, la racine carrée de la loi entrée-sortie et les limites de la gamme de vérins ont été vérifiées sur ces pages. Le repère latéral du DTS4 confirme le pic d’environ 80 kN. |
| QB.1 à QB.3 | DTS5 et DTS6, p. 25, et bilan de puissance, p. 20. La ligne NX860VAF donne 64 N·m en rotation lente. Le schéma de transmission donne le rendement de 98 %. |
| QC.1 à QC.3 | DRS2, p. 28, et DTS7, p. 26. Le DRS2 indique le sens du vent et les points A et G. La simulation donne la contrainte de von Mises en Pa, le déplacement en mm et la limite élastique en Pa. |

Le DR1 est restitué sous forme de tableau. Pour le DRS1 et le DRS2, les corrigés donnent les liaisons et les actions à reporter avec leurs emplacements et leurs orientations.

## Points de vigilance sur l’énoncé et les modèles

- **Q2.4 et Q4.4.** L’introduction de la partie 4 annonce un passage de deux à quatre jours. Le passage précédant la Q4.4 mentionne une autonomie initiale de trois jours. Le calcul de la Q4.4 porte sur les deux jours supplémentaires explicitement demandés. Le besoin de 249 600 kWh donne un minimum de 10 853 véhicules avec l’énergie unitaire imposée.
- **Q3.3 et Q3.4.** Les 63 677 MWh du DT5 mesurent la production de 2024. Les 42 GWh de la mise en situation représentent une consommation annuelle et servent au calcul de la Q2.4. Le scénario tout diesel est construit à production 2024 identique. Les facteurs du DT6 rendent le résultat en tonnes équivalent CO₂.
- **Q4.2 et Q4.3.** La puissance de 13,9 kW est calculée à l’entrée du bilan global batterie-roues. La Q4.3 fournit ensuite sa propre puissance électrique moyenne mesurée de 14 kW et sa durée de trajet. Le plafond de décharge porte sur l’énergie totale débitée par la batterie, trajets compris.
- **Q5.2 et Q5.3.** Les 2 500 machines du DT1 sont interprétées comme l’effectif maximal prévu en exploitation. Le masque laisse 4 094 adresses attribuables, ce qui couvre ce besoin. Un plafond d’exploitation relève de la configuration des équipements.
- **QA.1.** Le DRS1 représente les mouvements dans un plan. La translation corps-tige y est modélisée par une glissière. Le pivot glissant serait le modèle spatial si le guidage autorisait aussi une rotation axiale. La rotule en bout de tige est explicitement nommée dans le DTS2.
- **QA.2 à QA.4.** L’introduction de la partie spécifique cite l’Enercon E-70. Le DTS3 illustre les positions particulières sur l’E-103 EP2. Les angles du DTS3 sont ceux demandés pour la course. Le DTS4 fournit l’effort sur un cycle de simulation de ±20°. Le diamètre de 71,4 mm est calculé sur la pleine section du piston et la conclusion porte sur la plage de diamètres et de courses indiquée dans le DTS2.
- **QC.1 à QC.3.** La formule de l’effort sur les pales utilise la vitesse relative de 66,8 m/s. Les 30 m/s décrivent la condition de vent extérieur. L’énoncé modélise le vent sur le mât par une pression répartie dont il donne la résultante. Le critère de résistance est vérifié pour les résultats statiques du DTS7, en comparant 9,732 MPa à 248,16 MPa. Le déplacement est relevé dans la légende en millimètres.
