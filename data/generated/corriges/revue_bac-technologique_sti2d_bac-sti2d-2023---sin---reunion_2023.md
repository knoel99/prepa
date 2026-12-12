# Bac technologique STI2D — Bac STI2D 2023 - SIN - Réunion 2023 · Revue

## Périmètre

Rédaction originale des deux corrigés : il n'y a pas de copie IA source à corriger. Le sujet 23-2D2IDSINLR1 a été lu en entier dans `sujet.txt` (32 pages imprimées). Les figures, graphiques et documents réponses ont été vérifiés dans le `sujet.pdf` du même dossier. Ce fichier intercale une page blanche et des en-têtes d'anonymat : les numéros de page cités ci-dessous sont ceux imprimés sur le sujet.

Le sujet compte **37 questions** : 25 dans la partie commune (Q1.1 à Q6.1) et 12 dans la partie spécifique SIN (QA.1 à QC.3). Les deux versions les traitent toutes, dans l'ordre et la numérotation du sujet. Aucun rapport de jury n'accompagne l'épreuve : le guidé ne contient aucun encadré de jury.

## Écarts et points d'interprétation du sujet

| Repère | Constat | Traitement dans les corrigés |
| --- | --- | --- |
| Q4.2, p. 6 | L'arrondi imposé (8 allers-retours) donne 212,8 km, alors que l'énoncé fixe ensuite 200 km. Cette valeur correspond à 7,5 allers-retours en moyenne (7,5 × 26,6 = 199,5 km). | Les 212,8 km sont donnés, puis les 200 km imposés sont utilisés. Le guidé explique l'origine probable de l'arrondi. |
| Q4.5, DT6 p. 14 | Le nombre de batteries se lit sur un dessin. À la résolution du PDF, la profondeur de la zone 5 est très voisine de la longueur d'une batterie. | Réponse : 3 batteries côte à côte, cohérente avec les 150 kWh stockés que l'énoncé annonce avant la Q4.7. L'autre orientation n'en loge que 2 ; le guidé le signale. |
| Q4.7, p. 6 | Le nombre de recharges dans la journée n'est pas précisé. | Hypothèse retenue : une recharge à chacune des 16 arrivées, soit 64,7 kWh restants. Variante sans recharge après le dernier trajet : 23 kWh. La conclusion de la Q4.8 est la même dans les deux cas. |
| QB.6, p. 22 | Le texte extrait a perdu la barre au-dessus de l'expression de P1 (lettres « ı » sans point). Le PDF montre une barre sur toute l'expression : P1 est le complément du OU exclusif. | P1 = 0, en accord avec les valeurs P0 = 0 et P1 = 0 obtenues par l'ordinateur de bord. Le guidé signale le piège de la barre oubliée. |
| QC.1, p. 23 | Le texte extrait a aussi perdu la barre au-dessus de « retard ». Le PDF montre le NON. « Pas chargées en moyenne à plus de 90 % » se traduit par une moyenne inférieure ou égale à 90. | Équation écrite avec NON Retard et la comparaison ≤ 90. L'inégalité stricte est signalée comme équivalente, sauf pour une moyenne exactement égale à 90 %. |
| QC.2, DTS5 p. 29 et DRS3 p. 32 | La fonction s'écrit `lectureDonnees` dans le DTS5 et `LectureDonnees` dans le DRS3. | Les lignes préimprimées du DRS3 sont recopiées telles quelles. |
| QA.1, DRS1 p. 30 | Quatre mots pour six blocs ; cinq cases grisées sans légende. | Les trois capteurs reçoivent « Acquérir », le convertisseur « Adapter », le contrôleur « Traiter » et l'émetteur/récepteur « Communiquer ». Les cases grisées sont attribuées d'après leur position : entrées, liaisons capteurs–convertisseur, convertisseur–contrôleur, contrôleur–émetteur/récepteur et bus LIN. |
| QB.4, DRS2 p. 31 | L'octet de contrôle de la trame vaut 125, somme simple des deux octets de données (75 + 50). La norme LIN prévoit un checksum inversé ; le sujet simplifie la trame. | La question ne porte pas sur le checksum. Les corrigés ne citent l'égalité 125 = 75 + 50 que comme contrôle de lecture. |
| DR3, p. 17 | La graduation « 3500 » de l'axe Y ne correspond pas exactement à l'échelle 1/20 : mesurée sur le PDF, elle tombe vers 3 200 mm. L'échelle est vérifiée sur l'axe X, où 2 500 mm donnent 125 mm sur le dessin. | L'identification de G1 et le tracé de la cote utilisent l'axe X et les coordonnées de l'énoncé ; ils n'en dépendent pas. |
| Divers | Coquilles sans incidence : « state of heath », « l'e_tram », « la charge des batteries est insuffisant ». | Aucune incidence sur les réponses. |

## Lectures graphiques

| Document | Lecture sur le PDF | Précision et incidence |
| --- | --- | --- |
| DT1 1/2, p. 9 | Histogramme : 365 274 et 160 000 personnes, valeurs imprimées. Secteurs : voiture 81 %, train 8 %, avion 5 %, camping-car 4 %, autocar 1 %, autres 1 %. | Les petites parts sont attribuées d'après la position des icônes. Seules les parts de la voiture et du train sont citées. |
| DT1 2/2, p. 10 | Flèches classées par épaisseur et teinte : 30 000 véhicules par jour depuis le sud-ouest (Saint-Jean-de-Luz) ; 15 000 depuis le nord (Tarnos, Ondres), le nord-est (Saint-Martin-de-Seignanx) et le sud (Ustaritz) ; 7 500 depuis le sud-est (Mouguerre) ; plusieurs flux de 1 000. | Le flux de 30 000, le seul sans parc relais, fonde la Q1.3. |
| DR1, p. 16 | Trois parcs relais entourés : au nord (Tarnos), au nord-est (Navarre) et au sud, entre Bassussarry et Villefranque. | L'étiquette du parc sud est illisible à cette résolution : il est désigné par sa position, sans nom. |
| DT2, p. 11 | Valeurs imprimées sur les barres : 1 544, 1 189, 360, 244, 438 et 274 gCO₂e/km. | Lecture exacte. |
| DR2, p. 16 | Points des courbes : tramway environ 3,7 € à 18 000 voyageurs par jour et 2,5 € à 36 000 ; Trambus environ 3,15 € et 2,2 €. À 21 918 voyageurs par jour : environ 3,45 € et 2,95 €. | Lecture à 0,05 € près. L'écart d'environ 0,5 € par voyageur et la conclusion n'en dépendent pas. |
| DT4, p. 13 | Fréquences du lundi au vendredi : 20 min de 6 h à 7 h, 15 min de 7 h à 19 h, 30 min de 19 h à 0 h. | Lecture exacte : 61 départs. |
| DT6, p. 14 | Zone 5 : environ trois largeurs de batterie sur une longueur de batterie. | Voir la ligne Q4.5 du tableau précédent. |
| DR3, p. 17 | G1 mesuré vers (1 830 ; 2 100) mm, G2 vers (700 ; 2 700) mm, G3 vers (500 ; 200) mm. | Mesures approchées ; G1 est le seul point compatible avec G (1 830 ; 2 090). |
| DTS1, p. 24 | Shunt de 12 mΩ sur le schéma fonctionnel ; formules du SoC et du SoH. | Le texte extrait et le PDF concordent. |
| DTS3 et DTS4, p. 26 et 27 | Bus LIN entre l'ordinateur de bord et les trois blocs ; boucle de l'algorigramme revenant au test « Activer la charge ? », sorties « non » vers les ordres d'arrêt. | Structure reprise dans le pseudo-code de la QC.2. |
| DRS2, p. 31 | Suite de bits lisible dans le texte et dans le PDF ; cases grisées sous Sync, Id, Data 1, Data 2 et Checksum. | Découpage en 64 bits de trame, conforme au calcul de la QB.1. |

## Vérifications de fond

- **Calculs refaits** : 876 000 km ; 1 352 544 000 g et 213 744 000 g, soit 1 138,8 t d'écart (84,2 %) ; 8 000 000 / 365 = 21 917,8 voyageurs ; 61 / 8 = 7,625 ; 8 × 26,6 = 212,8 km ; 200 × 3,7 = 740 kWh ; 740 / 50 = 14,8 ; 150 / 3,7 = 40,5 km ; 500 × 5/60 = 41,67 kWh ; 150 − 752 + 666,7 = 64,7 kWh ; 264 × 9,81 = 2 589,84 N ; 2 589,84 × 0,670 = 1 735 N·m ; 0,012 × 400 = 4,8 V ; 5 / 4 096 = 1,2207 mV et 1,2207 / 12 = 0,1017 A ; 64 / 1 000 = 64 ms et 3 × 64 = 192 ms.
- **Bilan de la Q4.7** : l'énergie avant la k-ième recharge vaut 150 − 47 k + 41,67 (k − 1). Elle reste positive jusqu'à k = 16 (23 kWh) et le niveau après recharge ne dépasse jamais 144,7 kWh, sous la capacité de 150 kWh. Les calculs utilisent 41,67 kWh et non 41,7 pour éviter un écart d'arrondi (16 × 41,7 = 667,2).
- **Décodage LIN** : Sync = 0101010101, conforme à l'octet 55 hexadécimal émis poids faible en tête. L'identifiant lu, (101011)₂, est celui que l'énoncé impose avant la QB.6. SoH = (01001011)₂ = 75 et SoC = (00110010)₂ = 50 sont des pourcentages plausibles, alors que la lecture sans inversion des bits donnerait 210 pour le SoH.
- **Parité** : P0 = 1 ⊕ 1 ⊕ 0 ⊕ 0 = 0 et P1 = NON(1 ⊕ 1 ⊕ 0 ⊕ 1) = 0, identiques aux valeurs recalculées par l'ordinateur de bord.
- **Algorithme** : pour la QC.3, la condition de la ligne 7 vaut 0 quand le véhicule est en retard et que EBatt ≥ Emin : la boucle se termine par stopperCharge, conformément au cas 2 du DTS5.

## Erreurs relevées et corrections

Rédaction originale : aucune erreur de source à corriger. Les relectures ont harmonisé les valeurs entre le brut et le guidé, notamment l'énergie de biberonnage (41,67 kWh dans les calculs, 41,7 kWh dans le texte). Elles ont aussi écarté toute conclusion qui ne reposait pas sur une valeur lue ou calculée. Les réponses qui dépendent d'une lecture graphique (Q3.2, Q4.5 et Q5.1) indiquent leur précision ou leur méthode de lecture.
