# Bac technologique STI2D — EDS 2I2D et EE 2021 (mars) 2021 · Revue du corrigé

## Périmètre

Relecture interne de la rédaction originale à partir du sujet de 33 pages. Les 43 questions sont traitées dans les deux versions, dans l’ordre de l’énoncé. La partie commune compte 28 questions. La partie spécifique en compte 15 en incluant les deux choix. Le candidat traite B et l’un des choix A ou C.

## Limites de l’extraction et vérification des figures

Le fichier sujet.txt a été lu intégralement. Plusieurs figures y sont réduites à leur titre ou à des légendes isolées. Le PDF présent dans le même dossier a permis de lire les données manquantes. Les relevés de courbes et d’histogrammes restent des estimations à la précision des graduations.

| Repère | Élément absent ou partiel dans le texte | Lecture et traitement dans les corrigés |
| --- | --- | --- |
| Q1.1, Q3.1, Q4.1 et Q4.6 (DT1, p. 11) | Texte des exigences et liens du diagramme | Lecture des exigences d’accessibilité, de réduction des dépenses, de couverture solaire à 15 % et de visite par tablettes Wi-Fi et QR codes. L’exigence réseau porte sur 60 tablettes simultanées. |
| Q1.2 à Q1.4 (DT3, p. 12) | Barres, échelles et valeurs relatives des étapes du cycle de vie | Lecture et addition des hauteurs sur l’échelle propre à chaque histogramme. Les bilans acier et bois sont arrondis et les rapports présentés comme des ordres de grandeur. |
| Q1.5 et Q1.6 (DT4 et DT5, p. 13) | Zones de performances et valeurs du bilan de gaz à effet de serre | Comparaison des centres des zones du DT4. Lecture de −0,35 kg éq. CO₂ pour un mètre carré de paroi en béton de chanvre au DT5. |
| Q2.1 et Q2.5 (DT6, p. 14) | Cote de hauteur réduite à l’unité « mm » dans l’extraction | Lecture de 5 982 mm pour la hauteur. La coupe confirme 200 et 300 mm pour le béton de chanvre et 20 mm pour l’enduit. |
| Q2.3, Q2.6 et Q2.8 (DT8 à DT10, p. 16–17) | Tableau des résistances superficielles, températures mensuelles et flèches du Sankey | Sélection de la ligne de flux horizontal en contact avec l’extérieur. Moyenne des températures sur les 212 jours de chauffe. Lecture de 41 025 kWh sur la flèche des déperditions. |
| Q4.2 à Q4.6 (DT14, p. 20) | Adresses des postes et du routeur | Lecture du préfixe /24 et des six adresses déjà attribuées sur le réseau interne, dont celle du routeur. Calcul des deux plages libres entre les adresses réservées ou prises. |
| Q A.1 et Q A.2 à A.4 (DTS1, DTS2 et DRS1, p. 28–29 et 32) | Parcours du fluide, positions des cases et symboles des formules | Lecture de la chaîne, du diamètre intérieur de 16 mm et des relations du formulaire. Restitution des cases du DRS1 sous forme de tableau. |
| Q C.2 et Q C.3 (DTS7 et DRS2, p. 31 et 33) | Courbes de démarrage et emplacement des cases du schéma | Lecture du plateau vers 435 L·h⁻¹, soit un écart d’environ 65 L·h⁻¹. Inscription des quatre blocs directs et du retour négatif dans l’ordre du DRS2. |

## Conventions et limites des conclusions

- **Q2.2 à Q2.8** — Dans le DR1, l’unité imprimée sous la conductivité comporte m⁻². La relation du DT7 utilise la conductivité en W·m⁻¹·K⁻¹. La moyenne extérieure est pondérée par les durées mensuelles, ce qui donne 6,19 °C. La moyenne simple des sept températures donne 6,17 °C et conduit au même ordre de grandeur. Le flux sur la saison est calculé avec le coefficient imposé de 0,4 W·m⁻²·K⁻¹. L’écart avec la simulation vaut environ 4 300 kWh à partir du DR2 et environ 4 000 kWh à partir des 37 000 kWh arrondis de l’énoncé.
- **Q3.1 à Q3.7** — Le besoin annuel de 30 000 kWh est celui retenu par l’énoncé. Le DT11 sert à choisir l’inclinaison et le DT12 à calculer le cumul annuel de 1 117 kWh/m². Les deux tableaux présentent des valeurs différentes une fois ramenées au même intervalle. Les Q3.4 à Q3.6 conduisent à appliquer les 18,6 % à l’énergie reçue par la surface des cellules, soit environ 303 kWh par panneau et par an. La fiche présente toutefois le rendement comme celui du module. Avec la surface hors tout de 1,628 m², ce rendement donnerait environ 338 kWh par panneau et par an avant pertes supplémentaires. La marge de 50 kWh sur 15 panneaux est celle du calcul sur la surface des cellules.
- **Q4.6** — Le résultat de 248 adresses libres valide la capacité d’adressage pour les deux groupes. La qualité de la connexion simultanée reste à mesurer sur le réseau Wi-Fi.
- **Q A.4 et Q A.5** — Le calcul adopte une recirculation vers le même bassin. Les 1,5 mCE de pertes régulières s’ajoutent aux pertes singulières. La cote de 1,50 m du DTS1 décrit la hauteur du bassin. Le résultat de 5,12 mCE et 6,98 W est cohérent avec les 7 W de l’essai. La plage de débits et la hauteur annoncée permettent une présélection. La vérification simultanée du débit et de la hauteur demande une courbe de pompe.
- **Q B.3 à Q B.5** — Le facteur de puissance mesuré donne environ 9,29 W de puissance active et sert au calcul du rendement au point d’essai. Les 8,45 var correspondent au modèle sinusoïdal attendu par le triangle des puissances. Si la tension et le courant sont déformés par le gradateur, le calcul à partir de l’apparente et de l’active donne la puissance non active totale. Les seules mesures du DTS4 ne permettent alors pas d’isoler la puissance réactive.
- **Q C.3 à Q C.5** — Une faible variation dans la lecture du plateau laisse le débit simulé sous 450 L·h⁻¹. Le verdict hors tolérance est donc robuste à la précision du DTS7. L’action intégrale proposée requiert un réglage stable et une marge de commande suffisante.

## Contrôles éditoriaux

Les deux corrigés reprennent les 43 repères du sujet, chacun suivi d’une solution. Le guide place une à deux indications avant chaque solution et propose des rappels de cours. La vérification porte aussi sur les trois fichiers livrés, les en-têtes, les sections d’ouverture et de bilan, la taille relative du guidé et les délimiteurs des formules.
