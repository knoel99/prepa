# Bac technologique STI2D — au format PDF 2016 · Revue du corrigé

## Périmètre de la relecture

Épreuve 16ET2D, enseignements technologiques transversaux, théâtre du centre culturel des Quinconces au Mans. Les deux corrigés ont été rédigés à partir des 23 pages de `data/sources/annales/bac-technologique_sti2d_au-format-pdf_2016/sujet.txt`. Les figures et les documents réponses ont été relus dans le fichier `sujet.pdf` du même dossier. Les exemples publiés ont servi de modèles de forme uniquement.

La relecture porte sur une rédaction originale. Aucune copie antérieure ni aucun rapport de jury n’ont servi à établir les réponses. Les points ci-dessous indiquent les risques d’erreur repérés et le traitement retenu dans les deux versions.

| Partie du sujet | Questions traitées | Documents exploités |
|---|---:|---|
| 1.1 à 1.6, chantier et ciments | 6 | DT1, DT2, DR1 |
| 2.1.1 à 2.1.9, éclairage et DMX | 9 | DT3 à DT5, DR1 et DR2 |
| 2.2.1 à 2.2.4, acoustique | 4 | Simulation p. 6, DT6, DT7, DR2 |
| 2.3.1 à 2.3.12, monte-orchestre | 12 | DT8 à DT11, DR3 |
| 2.4.1, synthèse des trois équipements | 1 | Ensemble de la partie 2 |

**Les 32 questions sont traitées dans l’ordre du sujet.** La synthèse finale relève de la question 2.4.1. Les réponses courtes de 1.6 et 2.1.2 comportent chacune quatre lignes de rédaction.

## Figures absentes ou incomplètes dans le texte extrait

| Repères | Limite du texte et contrôle dans le PDF local |
|---|---|
| Q1.1 à Q1.6 | Le texte de DT1, p. 10, entremêle plusieurs branches. La formation et la sous-traitance relèvent de 1.3. La propreté du chantier (1.2.1) est mentionnée pour son effet sur les riverains. Le schéma et l’histogramme de DT2, p. 11, donnent les parts 40 % et 60 % ainsi que les facteurs 866 et 648 kg éq. CO₂/t. |
| Q2.1.1 et Q2.1.2 | Le tableau LED de DT3, p. 12, manque dans le texte. La ligne « White » à 5 m indique 150 lx. Le diamètre est estimé grâce au cône et à la cote de 0,80 m à 3 m. Les mesures de l’halogène à 5 m sont 2,16 m et 947 lx. |
| Q2.1.3 et Q2.1.4 | Les tracés de DR1, p. 21, sont absents du texte. Les couples de tensions perturbés sont −1 V et 4 V, puis 6 V et 1 V. Le chronogramme reproduit les six commutations utiles. Aucune durée absolue n’est attribuée aux plateaux de ce dessin sans graduation temporelle chiffrée. |
| Q2.1.5 à Q2.1.9 | Le relevé de DT4, p. 13, et les poids des DIP de DT5, p. 14, ont été lus dans le PDF. Les octets ont été décodés sur le tracé avant comparaison avec les consignes. Les colonnes du DR2, p. 22, distinguent la commande de vert seul et la nouvelle trame de contrôle. |
| Q2.2.3 et Q2.2.4 | L’ordre des cinq blocs a été contrôlé sur DR2 et DT7, p. 16. La courbe à mesurer est la simulation de la p. 6. Le schéma de DT6, p. 15, fournit uniquement la méthode. L’arrêt à environ 0,25 s et le passage à 20 dB vers 1,75 s donnent une durée proche de 1,5 s. |
| Q2.3.1 à Q2.3.7 | DT8 et DT9, p. 17 et 18, ne conservent presque que leurs titres dans le texte. Le PDF montre les magasins des deux bandes, les niveaux et le logement de 770 mm. Les légendes cinématiques ont été rapprochées du détail AB et de la coupe AA-AA de DT11, p. 20, puis des flèches du DR3, p. 23. |
| Q2.3.8 à Q2.3.12 | La chaîne d’énergie de DR3 fournit le pas de 52,9 mm/tr, les dentures de 21 et 54 dents, le rapport unitaire du renvoi et les rendements 0,98, 0,96 et 0,70. Les caractéristiques du moteur et du réducteur sont celles de DT10, p. 19. |

Le PDF local a permis de retrouver toutes les données nécessaires. **Le diamètre du faisceau LED et les deux instants de la simulation acoustique restent des lectures approchées.**

## Contrôles de fond et choix de calcul

### Construction

- **Q1.2 à Q1.5 — Risque majeur de confusion entre les ciments.** Le B-L utilisé pour les deux lots émet 648 kg éq. CO₂/t. Le facteur 759 correspond à l’A-L. Les 15 000 m³ nécessitent 4 500 t de ciment. L’écart de 218 kg éq. CO₂/t donne 981 000 kg éq. CO₂ évités. Rapporté au CEM I, le gain est de 25,17 %, supérieur à 22 %. Cette conclusion est limitée au ciment.
- **Q1.6 — Portée de la proposition.** Le CEM III/B est le moins émetteur du graphe. Son emploi est proposé sous condition de performances adaptées à l’ouvrage. Les autres pistes concernent les surplus, les transports et les coffrages.

### Éclairage et acoustique

- **Q2.1.1 — Incertitude de lecture.** L’extrapolation du diamètre donne 1,33 m à 5 m. L’ouverture nominale de 15° donne environ 1,32 m par trigonométrie. Les calculs du tableau conservent la proportion issue de l’exemple de DT3 avant arrondi, soit environ 209 lm et 10 lm/W. Pour l’halogène, le produit demandé par DR1 donne 3 470 lm, légèrement différent du flux nominal de 3 400 lm inscrit dans la ligne MFL. La comparaison distingue l’efficacité et l’éclairement effectivement obtenu avec un appareil.
- **Q2.1.5 et Q2.1.6 — Réglage.** Les poids 1, 4 et 8 activent les DIP 1, 3 et 4. Le DIP 10 reste sur OFF. À mi-échelle, 127 et 128 sont équidistants de 127,5. Les deux versions choisissent 128 par arrondi supérieur. Le maximum de luminosité du mode 1 est 189.
- **Q2.1.8 et Q2.1.9 — Risque majeur d’inversion des bits.** De D0 à D7, les relevés sont `11001100` et `10011011`. De D7 à D0, ils donnent `00110011` et `11011001`, soit 51 et 217. Les canaux 15 et 16 portent déjà les valeurs 128 et 100. Avec les bonnes échelles, les quatre consignes sont retrouvées à l’arrondi près.
- **Q2.2.4 — Origine du temps.** Le niveau passe d’environ 80 à 20 dB. L’abscisse finale inclut 0,25 s avant extinction de la source. La différence des abscisses désigne le préréglage opéra de DT7.

### Monte-orchestre

- **Q2.3.2 et Q2.3.3 — Arrondi décisif.** La structure et les 104 personnes exercent ensemble 22 278,51 daN. Cinq colonnes sont insuffisantes de 28,51 daN. Six suffisent dans le modèle de charge uniformément répartie.
- **Q2.3.6 — Cotes retenues.** Du rangement à la scène, les trois intervalles sont de 2 870, 2 630 et 450 mm. La dalle sous RP2 et le logement de levée restent en dehors du trajet. Les 5 950 mm à 50 mm/s donnent 119 s.
- **Q2.3.8 et Q2.3.9 — Changement de cas de charge.** En mouvement, les 10 t s’ajoutent aux 13 350 kg de structure, sans public. Le rendement de 0,65856 s’applique entre les arbres des motoréducteurs et la plateforme. La puissance utile de 11,45 kW exige au total 17,39 kW à ces arbres, soit 8,70 kW chacun.
- **Q2.3.10 et Q2.3.11 — Arrondi du rapport.** La fraction 21/54 est conservée pour calculer les 145,83 tr/min. Avec 0,39, on obtient 145,4 tr/min. Cet écart ne modifie pas la conclusion.
- **Q2.3.12 — Vérification à la vitesse nominale.** Les 152 tr/min du DT10 conduisent à 0,0521 m/s et à environ 114 s sur la course complète. Les 9,06 kW requis par arbre à cette vitesse restent sous les 9,90 kW déduits des 11 kW moteur et du rendement 0,90. Le couple indiqué de 690 N·m sert de comparaison distincte. Le calcul ne suppose pas que ce couple et la vitesse nominale soient disponibles simultanément. La tension effective du réseau de la salle n’est pas précisée. Le couplage évoqué est conditionné à un réseau triphasé de 400 V entre phases.
- **Portée de la conclusion.** Le cahier des charges fixe trois minutes au maximum pour la charge indiquée. Cette exigence est vérifiée en régime de levée uniforme. Les données ne garantissent pas une régulation exacte à 0,05 m/s. Aucun temps de démarrage ou de freinage n’est fourni.

## Vérification éditoriale

Chaque corrigé contient une présentation, 32 titres de question, 32 solutions et un bilan. Le guide comporte 47 indications, des rappels de cours et des contrôles de méthode. Les documents réponses sont restitués par des tableaux, un chronogramme en texte et des indications de position sur les schémas. Les formules ont été contrôlées avec KaTeX en local.
