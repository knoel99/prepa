# Bac technologique STI2D — Bac STI2D - Systèmes d'Information et Numérique - Nouvelle Calédonie 2023 2023 · Revue

## Sources et périmètre

Les deux corrigés ont été rédigés à partir de l’énoncé 23-2D2IDSINNC1. La relecture a confronté les 35 questions de `sujet.txt` et leurs documents techniques et réponses au `sujet.pdf` conservé dans le même dossier. Les numéros de page ci-dessous sont ceux imprimés sur le sujet. Les vérifications portent sur les calculs, les valeurs reportées et les conclusions permises par l’énoncé.

## Limites de l’extraction texte

| Questions | Limite de `sujet.txt` | Vérification dans le PDF |
| --- | --- | --- |
| Q1.2 | Les liens du diagramme de contexte sont absents. Le DT3 indique seulement un carburant renouvelable pour le multiflux. | La figure 1, p. 3, identifie le biométhane. |
| Q1.3 et Q1.4 | Les barres et graduations du DT3 sont absentes. Le crédit de production de $-1{,}25 \times 10^6$ reste lisible dans le DR1. | Le DT3, p. 10, donne un transport d’environ $1{,}94 \times 10^6$ pour la collecte classique et $0{,}42 \times 10^6$ pour le multiflux. Ces deux lectures sont approximatives. |
| Q2.3 et Q2.4 | L’espacement des sacs orange et la référence du motoréducteur ne figurent pas dans le texte de la figure 2. | La figure 2, p. 5, donne 1,5 m et la référence du modèle 1. Le DT5, p. 11, fournit les vitesses. |
| Q3.2 et Q3.3 | Le DR2 conserve les champs de la trame, tandis que les correspondances du DT6 manquent. | Le DT6, p. 12, confirme l’adresse générale `$00`, l’adresse `$30` de la chaîne 3 et l’ordre `$01` d’ouverture de la trappe orange. |
| Q3.4 à Q3.9 | Le format et la durée d’un bit se déduisent du texte. Le détail des niveaux et l’ordre des bits sont graphiques. | La figure 4, p. 7, donne l’ordre bit 0 à bit 7. Le DR3, p. 17, montre deux bits de données à 1. La parité vaut 0 et l’octet vaut `$11`, soit la fermeture de la trappe orange d’après le DT6. |
| Q4.1 à Q4.4 | L’extraction conserve le rendement de l’onduleur. Le rendement des modules standard et le résultat annuel de simulation manquent. | Le DT7, p. 13, donne 15 % pour les panneaux standard. Le DT8, p. 14, donne 48 575 kWh/an côté alternatif. |
| Q A.1 à Q B.4 | Les durées et branchements du DRS1 ainsi que les valeurs des exigences du DTS1 sont sur des images. | Le DTS1, p. 24, et le DRS1, p. 26, permettent de vérifier les trajets, les durées, les critères de choix de caméra et les seuils RVB. |
| Q C.1 et Q C.2 | Les noms de signaux sont présents dans le DRS3. Les liaisons du DRS2 n’apparaissent pas dans l’extraction. | Le DRS2, p. 27, donne les origines et destinations reportées en tableau dans les deux corrigés. |
| Q C.5 et Q C.6 | L’extraction a perdu les deux barres de négation, ce qui change la table de vérité. | L’équation de la p. 23 fait le OU des deux entrées de position niées, puis le ET avec Imax. Les six sorties du DRS5 sont **0, 1, 0, 1, 0, 1** dans l’ordre imprimé. |

## Écarts et données à interpréter

- **Q2.2 — arrondi du volume.** La valeur de 1 384 sacs est donnée au début de la partie et conduit à 1 730 sacs après majoration. Le calcul à partir du volume sphérique non arrondi donne environ 1 719 sacs après majoration. Le nombre de 1 800 sacs est imposé pour la suite.
- **Q3.9 — portée de la parité.** Deux inversions de bits peuvent conserver une parité paire. La cohérence de l’ordre `$11` pour la trappe orange est vérifiée séparément dans le DT6.
- **Q4.2 à Q4.4 — périmètre de l’estimation.** Le temps de retour de 16,3 ans repose sur la recette brute au tarif indiqué. Les quelque 3,9 t de CO₂ évitées par an reposent sur le facteur du kWh fourni par le sujet.
- **Q A.2 et Q A.3 — nombre d’essais et durée.** Le trajet demandé compte dix prises de vue au total. Les durées de 650,2 ms et 1 104,1 ms comprennent les décisions de 0,1 ms. Le résultat maximal valide le délai global de 1,5 s. La durée d’ouverture de 0,6 s du DRS1 ne suffit pas à établir le respect du sous-critère strict « moins de 0,6 s » pour l’évacuation.
- **Q B.2 — écart dans le cahier des charges.** Le DTS1 indique 2 048 × 1 048 pixels et le DTS2 donne 2 048 × 1 088 pixels pour la LXG-20CP. C’est la seule caméra du tableau qui réunit Raw Bayer et 50 images par seconde. Le respect du format exact exigerait une précision sur l’exigence ou sur un recadrage possible.
- **Q B.4 et Q B.5 — portée du triplet moyen.** Le triplet (26, 190, 45) vérifie les conditions sur la nuance verte. La décision globale requiert au moins 145 600 pixels classés dans cette couleur. L’effectif par couleur manque dans l’énoncé.
- **Q C.6 — portée du diagramme.** Le DRS2 permet de justifier le signalement à l’opérateur si le blocage s’accompagne d’une surintensité. Pour vérifier la coupure du moteur aussi exigée par le DTS1, il faudrait le schéma de la commande correspondante.
