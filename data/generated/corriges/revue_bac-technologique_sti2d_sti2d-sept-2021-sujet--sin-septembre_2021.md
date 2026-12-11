# Bac technologique STI2D — STI2D sept-2021-sujet -SIN (septembre) 2021 · Revue du corrigé

## Périmètre

La relecture porte sur les deux versions du corrigé original de l’épreuve 21-2D2IDSINME3. Les 36 pages numérotées de la transcription ont été lues, du sujet aux documents réponses. Le PDF voisin a servi à vérifier les éléments graphiques. Chaque version traite les 26 questions de la partie commune et les 24 questions de la partie spécifique. Les deux options B et C sont données pour l’entraînement, avec le rappel du choix obligatoire à l’épreuve. [Transcription du sujet](../../../../sources/annales/bac-technologique_sti2d_sti2d-sept-2021-sujet--sin-septembre_2021/sujet.txt) · [PDF du sujet](../../../../sources/annales/bac-technologique_sti2d_sti2d-sept-2021-sujet--sin-septembre_2021/sujet.pdf)

## Limites de l’extraction texte

| Questions | Élément graphique absent ou incomplet dans le texte | Vérification dans le PDF local |
|---|---|---|
| Q1.1, Q1.3 et Q1.4 | Barres des facteurs d’émission du DT1, page 11 | Le fioul est à 466, le gaz à 222 et l’électricité à 180 kg éq. CO₂ par MWh utile. La moyenne bois de 37 figure aussi dans le texte. |
| Q2.2 à Q2.4 | Diagramme circulaire des PM10 du DT1, page 12 | Les parts résidentielle et routière se lisent à 29 % et 25 %. Les proportions à appliquer au chauffage au bois et aux foyers ouverts sont données dans le texte sous le diagramme. |
| Q3.5 et Q3.6 | Courbes de production, consommation et échanges du DT6, page 15 | Les valeurs retenues pour 2019 sont des lectures approchées, autour de 1,65 million de tonnes pour la production et 1,80 million pour la consommation. Le nombre de foyers a la même précision graphique. |
| Q4.1 et Q4.11 | Traits de liaison du DR1 et branches du DR2, pages 17 et 18 | Les corrigés donnent les trajets à repasser, puis les deux conditions et les étiquettes des branches de l’algorigramme. |
| Q4.2 à Q4.4 | Tracés des courbes de chauffe du DT7, page 15 | La droite de consigne à 20 °C donne une ordonnée entre 42 et 43 °C pour 7 °C dehors. L’arrondi supérieur à 43 °C sert ensuite au bilan thermique. |
| Q4.6 et Q4.7 | Fiche du motoréducteur du DT8, page 16 | La fiche indique 3 tr/min. À cette vitesse, un tour correspond à un cycle complet de 20 s. |
| Q4.8 à Q4.11 | Droite et zone grisée du DT9, page 16 | Le rapport des masses se lit vers 7,7. Les limites de la zone idéale sont 1,2 et 1,4. Le débit d’air calculé à partir du rapport est approché. |
| QA.1, QA.4 à QA.6 | Schémas du DTS2 et du DRS1, courbes du DTS3, pages 27, 28 et 31 | Les schémas situent les jauges et les signaux à nommer. Le point nominal de la courbe à 10 V donne 20 mV. |
| QB.3 et QB.4 | Capture HTTP du DTS7 et table du DTS8, page 30 | Les octets hexadécimaux `31 39 39 38` donnent la chaîne `1998`. La ligne de réponse contient `200 OK`. |
| QC.2 et QC3 | Chronogramme de la liaison série, page 24 | Les bits utiles sont `0 1 0 1 0 1 0 0` dans l’ordre d’émission. Le codage du caractère contient dix bits en comptant start et stop. |
| QD.1 et QD.2 | Flèches du DRS4, capture et schéma du réseau, pages 25, 29 et 34 | Le diagramme donne l’ordre 2, 3, 1, 4. La capture permet de retrouver la MAC et l’IP source du PC 1. |
| QD.3 et QD.4 | Cases de calcul et tests de l’algorigramme DRS5, page 35 | Le calcul emploie le PCi et un écart signé. L’alerte se déclenche lorsque le stock est strictement inférieur à 450 kg. Un écart strictement positif s’affiche en rouge. |

Les réponses aux documents à compléter sont transcrites sous forme de tableaux, de trajets ou de pseudocode. Les valeurs issues de courbes restent limitées par les graduations des figures.

## Vérifications de fond

- **Q1.3 et Q2.4.** Les contributions en gaz à effet de serre sont pondérées par les parts d’usage indiquées. Le scénario PM10 divise par huit la seule part des foyers ouverts. La baisse de 10,15 % est rapportée au total initial. La part du chauffage résidentiel au bois après le remplacement se calcule avec le nouveau total.
- **Q3.2 à Q3.6.** Les 10 318,95 kWh de chaleur utile conduisent à environ 2 465 kg de granulés et à 4,11 m³ de stockage. La capacité du silo varie avec la hauteur. La justification retient la configuration de 4,6 m³. Le calcul du nombre de foyers utilise la production française.
- **Q4.2 et QC.2.** La consigne de 43 °C est issue de la courbe de chauffe et de l’arrondi imposé dans la partie commune. L’octet `2A`, soit 42 °C, résulte du chronogramme de la partie spécifique. Les deux parties sont indépendantes.
- **Q4.7 et Q4.11.** La masse de 420 g équivaut à 5,6 cycles complets. Six cycles complets apporteraient 450 g. Pour la régulation, un lambda trop haut appelle une diminution de la consigne de vitesse et un lambda trop bas appelle une augmentation.
- **QA.7 à QA.10.** Le quantum suit le modèle du DTS4, qui fixe la pleine échelle au code `1023`. Les quatre pas de masse donnent 7,82 kg avant prise en compte des 1,36 kg d’erreur. Les relevés espacés de quatre heures sont distinguables au débit moyen étudié.
- **QB.2 à QB.4 et QC3.** La partie entière calculée, 1 998 kg, concorde avec la chaîne ASCII transmise. Le statut 200 porte sur la réponse HTTP. En eBUS, les 33 octets exigent 330 bits encadrés. Les 137,5 ms calculées correspondent à la durée d’émission sans pause supplémentaire.
- **QD.4 et QE.1.** Les trois écarts signés sont −461, +590 et −205 kWh. Le calcul de la taille minimale utilise 14 700 enregistrements de 26 octets. La conversion est donnée en ko décimaux et en Kio.

## Vérifications de forme

Les deux textes reprennent les repères de l’énoncé, y compris la ponctuation des repères C1, C.2, C3 et C4. Chaque question comporte une solution et le guidé place au moins une indication avant celle-ci. Les deux corrigés comportent la présentation et le bilan. Les blocs mathématiques sont appariés et contiennent une seule relation par ligne.
