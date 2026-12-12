# Revue du corrigé — BTS CIM — Gant bionique, session 2025

## Périmètre

Relecture interne des deux corrigés originaux de l’épreuve E4. Les 1 135 lignes de `sujet.txt` ont été lues, de la page de garde au DR5/5. Le `sujet.pdf` du même dossier a fourni les éléments graphiques absents de l’extraction. Les deux versions suivent les cinq problématiques et traitent Q1 à Q36.

## Limites du texte et lectures du PDF

| Questions | Document et page PDF | Élément illisible ou absent du texte et restitution |
| --- | --- | --- |
| Q2, Q3, Q6, Q7 | DT8/16, p. 10 | Le tableau des matériaux, les relations du formulaire et le tableau comparatif sont des images. La ligne HMPE donne 116 GPa pour le module de Young et 3,6 GPa pour la résistance à la traction. La grille de choix de Q7 est restituée en tableau à partir du DT8/16 et des colonnes du DR1/5. |
| Q4 et Q5 | DR1/5, p. 29 | Les tracés du tendon artificiel sont des images. Le suivi du centre de la ligne verte à l’échelle 1:1 donne environ 140 mm déplié et 53 mm plié. Les extrémités et les courbures rendent ces longueurs approximatives, ainsi que la course calculée à partir de leur différence. |
| Q8 à Q11 | DT9/16 et DT10/16, p. 11–12 | Le tableau dimensionnel conduit à la vis $5\times 2$. Le développé de l’hélice donne la méthode de calcul de l’angle. L’abaque fournit environ 0,96 pour le rendement à $7{,}3^\circ$ et au facteur 0,005. Le couple est ensuite calculé pour la conversion de la rotation en translation. |
| Q15 à Q19 | DT13/16, p. 15 et DR2/5, p. 30 | Les valeurs extrêmes et dimensions des moteurs figurent en image dans le DT13/16. Sur le DR2/5, l’intersection à 3 mN·m donne environ 6 800 tr/min sur la droite noire. À vitesse nulle, le courant lu sur le pointillé rouge est voisin de 2,0 A. Ces deux résultats sont des lectures graphiques. |
| Q21 | DT6/16, DT9/16, DT11/16, DT12/16, DT14/16 et DR3/5, p. 8, 11, 13, 14, 16 et 31 | Le corrigé décrit une proposition à reporter sur la coupe C-C et en vue de bout. Le PDF situe les roulements, la gorge de retenue sur la vis, les logements de fixation dans le profilé et l’extrémité réduite côté poulie. La portée Ø5 H7/p6 est indiquée sur le DR3/5. Le tourillon Ø3 côté vis est un choix de montage cohérent avec la géométrie et le catalogue, dont la cote est à reporter au dessin. Le diamètre et la longueur des autotaraudeuses restent à dimensionner selon les avant-trous et le profilé. |
| Q27 à Q30 | DT14/16 et DT16/16, p. 16 et 18, et DR4/5, p. 32 | La convention de phase et les chronogrammes sont graphiques. Le front de B précède celui de A au retour, avec l’ordre inverse au serrage. La table de commande permet de renseigner les entrées du driver. Le schéma du DRV8800 confirme la mesure de courant en SENSE. |
| Q31 | DR4/5, p. 32 | Le premier losange de l’algorigramme impose un test strictement supérieur à 828. La cascade et ses affectations sont restituées dans l’ordre des branches. |
| Q32 à Q35 | DT15/16, p. 17 | Le graphe logarithmique donne environ 0,75 kΩ à 20 N. Le schéma confirme l’alimentation de 5 V, le FSR en branche haute et le suiveur après le diviseur. Le choix E12 et la vérification à 20 N portent sur les valeurs nominales. |
| Q36 | DR5/5, p. 33 | Le schéma vierge donne deux contacts normalement ouverts et des résistances de 56 kΩ. Le câblage est restitué avec R2 sur PA0 pour « + » et R1 sur PA1 pour « − ». |

## Points de vigilance et conventions retenues

- **Q1 et Q6.** Le modèle répartit l’effort nominal de 75 N sur les cinq doigts. Dans le HMPE, 15 N donnent 76,4 MPa, très en deçà de la résistance à la traction de 3,6 GPa. La validation du domaine élastique requiert une valeur distincte de $R_e$, absente du DT8/16. Le guide chiffre aussi la contrainte au haut de la tolérance de force.
- **Q5 et Q8 à Q15.** Une course minimale d’environ 132 mm découle de la mesure du DR1/5. Le dimensionnement de la vis repart des 150 mm et des 15 N prescrits. Les calculs sur la courroie emploient ensuite 3 000 tr/min et 5 mN·m à la vis. La sélection du moteur applique les nouvelles exigences au point de 3 mN·m et 6 200 tr/min.
- **Q7.** Les coches correspondent aux qualités établies par le DT8/16 ou déduites du principe, en particulier l’usure limitée par le roulement des billes. Une case laissée vide indique un inconvénient ou un critère que le dossier ne documente pas.
- **Q15.** La vitesse à 3 mN·m des moteurs est estimée avec une droite reliant la vitesse à vide et le couple de démarrage. La marge estimée du CR 2657 012 n’est que de 32 tr/min au-dessus du seuil de 6 200 tr/min. Le CXR 1741 est le plus compact des deux modèles admissibles selon cette estimation. Sa caractéristique en charge est confirmée par le DR2/5.
- **Q26.** Les 75 tours de vis correspondraient à environ 143 tours moteur avec le rapport de la Q12. La question impose 155 tours moteur pour le calcul sur un seul canal, qui donne 79 360 impulsions avec l’IE2-512.
- **Q28.** La ligne « freinage rapide » antihoraire du DT16/16 recouvre l’un des cas de la ligne de freinage lent lorsque PHASE vaut 0. L’affectation PHASE à 1, ENABLE à 0, MODE à 1 et nSLEEP à 1 sélectionne uniquement la ligne de freinage lent de la table.
- **Q31.** Le tableau de l’énoncé laisse les égalités aux seuils ouvertes. Les tests stricts du DR4/5 les affectent à la tranche inférieure. Les sorties sont reproduites telles que prescrites, y compris `$15` et `$16`. Si les quatre LED blanches sont raccordées à PB0–PB3 et la rouge à PB4, les masques correspondants valent 15 et 16 en décimal, soit `0x0F` et `0x10` en hexadécimal.
