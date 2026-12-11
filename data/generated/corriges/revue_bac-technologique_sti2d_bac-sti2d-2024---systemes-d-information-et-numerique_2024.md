# Bac technologique STI2D — Bac STI2D 2024 - Systèmes d'Information et Numérique 2024 · Revue

## Périmètre

Rédaction originale et relecture interne des deux corrigés de l’épreuve 24-2D2IDSINME1 du 20 juin 2024. Le texte du sujet a été lu intégralement, y compris les documents techniques et les documents réponses. Les figures du PDF local ont permis de compléter les données perdues à l’extraction. Les numéros de page sont ceux imprimés sur le sujet. [Transcription](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-2024---systemes-d-information-et-numerique_2024/sujet.txt) · [Sujet PDF](../../../../sources/annales/bac-technologique_sti2d_bac-sti2d-2024---systemes-d-information-et-numerique_2024/sujet.pdf)

## Figures et données manquantes dans la transcription

| Questions et support | Limite de la transcription et lecture utilisée |
|---|---|
| Q1.1 — DT2, p. 11 | Les secteurs et les pourcentages manquent. Le PDF donne 65 % puis 63 % pour la voiture et 8 % puis 9 % pour les transports en commun. |
| Q1.2 — DT1 et DT3, p. 10–11 | Le bloc « Permettre un débit » du DT1 manque. Il indique 1 500 personnes par heure et par sens, 2 000 avec des cabines supplémentaires et une vitesse maximale de 7,5 m·s⁻¹ sur 3 km. Le tableau du DT3 permet la comparaison des typologies. |
| Q1.4 et Q1.5 — DT4 et DT5, p. 11–12 | Les deux infographies manquent. Les facteurs d’émission sont de 300 et 10 g de CO₂ par passager-kilomètre. Le document de Tisséo donne un facteur de 30. |
| Q2.2 et Q2.3 — DR1, p. 18 | Les diagrammes de blocs et les rendements unitaires manquent. Le PDF donne 0,97, 0,96 et 0,92 pour le premier système, et 0,97 et 0,95 pour le second. La dernière étiquette du DR1 dessert les deux diagrammes. |
| Q2.4 et Q2.10 — DT7 et DT1, p. 13 et 10 | Les axes et tracés du DT7 sont incomplets. Le palier de la courbe Vitesse 2 est à 6,8 m·s⁻¹ et l’arrivée à l’Oncopole se lit vers 500 s. Pour la vitesse 1, le DR3 donne 560 s. Les objectifs de 10 min en pointe et 12 min en faible affluence figurent au DT1. |
| Q3.1 — DT8 et DR4, p. 14 et 20 | Les dimensions restent lisibles dans le texte. Le plan du PDF situe les places près de l’accès piéton de la gare et permet de compter deux groupes de cinq places adaptées dans le parking de 500 places. Le plan identifie également une place dans l’arrêt minute. |
| Q3.2 et Q3.3 — DT9, p. 15 | Les cotes et altitudes manquent. Le calcul utilise les altitudes du tablier de 144,414 m et 145,649 m, ainsi que les cinq cotes horizontales de 1N à 6N. La pente moyenne calculée, 3,85 %, concorde avec la pente indiquée sur le profil pour cette section. |
| Q4.3 et Q4.5 — schéma p. 8, DT1 et DT10, p. 10 et 16 | Le schéma confirme que l’angle de 70° est l’angle horizontal total, centré sur l’axe qui relie la caméra aux portes. Le besoin d’identification « dans de bonnes conditions » se lit sur le DT1 et donne un seuil de 40 pixels dans le tableau du DT10. |
| Q5.1, Q5.2, Q5.4 et Q5.5 — DT1, DT11, DR5 et DR6, p. 10, 17 et 21–22 | Le DT1 fixe les limites de +2 et +5 °C. Les flèches du DT11 précisent que les deux VB soufflent vers l’intérieur. Le DR5 situe les grilles à compléter et le DR6 montre les branches de l’algorigramme, dont l’arrêt commun de VEX en mode normal. Les tables des corrigés indiquent les sens et actions à reporter. |
| QA.3 à QA.6 — graphe p. 25 et DTS3, p. 31 | Les graduations et les courbes manquent en texte. Les lectures sont approximatives, avec 22 à 68 Mbit·s⁻¹ en montée et 2 à 16 Mbit·s⁻¹ en descente. Le saut de débit s’interprète avec la règle de connexion du DTS3 et la position du saut entre P3 et P2 sur le graphe. |
| QB.2 — DRS2 et DTS5, p. 35 et 31 | L’oscillogramme manque. La lecture des impulsions et l’ordre LSB en premier donnent les octets 0x15 et 0x38. Les bits de START, de parité et de STOP sont hors du champ de données. |
| QC.2 — DTS8 et DRS3, p. 33 et 36 | Les blocs et l’orientation des liaisons sont incomplets. Le PDF confirme la succession adaptation, CAN, traitement et interface relais. U_VENT est une tension d’alimentation commutée par le relais. Il est qualifié d’analogique au sens de grandeur de puissance, avec une commande logique de mise en service. |
| QC.3 — diagramme p. 28 et DRS4, p. 37 | Les gardes et la courbe manquent. Les trois commutations se lisent aux 2ᵉ, 4ᵉ et 6ᵉ traits verticaux pointillés. Le tracé est donné par paliers, les instants étant repérés graphiquement sans échelle de temps chiffrée. |
| QC.4 à QC.7 — DTS9, DRS4 et DRS5, p. 34 et 37–38, schéma p. 28 | La courbe logarithmique du DTS9 donne environ 60 kΩ à 35 °C. Les schémas confirment que la thermistance occupe la branche haute et que la tension aux bornes de R1 arrive sur A1. Les connexions à reporter sur DRS5 sont explicitées par les noms des broches. |

## Vérifications et conventions de calcul

- **Q1.3 et Q2.4.** Les 7 min de Q1.3 résultent d’un mouvement à 7,5 m·s⁻¹ avec un seul arrêt ajouté. En Q2.4, on lit le temps à la vitesse 2 sur un profil qui comprend les accélérations, les ralentissements et l’arrêt au CHU.
- **Q2.3 à Q2.9.** Le DR1 donne les rendements pour la comparaison des architectures. Le calcul de Q2.7 utilise les 95 % imposés dans l’étude des vitesses. Q2.6 conserve les chiffres intermédiaires de la vitesse angulaire. En additionnant les deux plages à partir du DR3 et de Q2.8, on trouve environ 15 568,3 kWh. L’économie de Q2.9 est calculée avec le bilan journalier de 15 569 kWh explicitement donné, ce qui conduit à 272,33 € au centime.
- **Q4.3 à Q4.6.** La géométrie du champ donne environ 8,40 m. Q4.4 impose 8,5 m pour le calcul de résolution et Q4.6 fixe la largeur par pixel à 0,32 cm. Les corrigés suivent ces valeurs de reprise et comparent les 50 pixels obtenus au seuil de 40.
- **QA.5 et QA.6.** Les besoins de 7 et 0,200 Mbit·s⁻¹ par cabine sont comparés aux capacités dans les sens respectivement montant et descendant. Le résultat de trois cabines est établi en supposant que leurs besoins maximaux s’additionnent sur le client WiFi de la zone.
- **QC.5 à QC.7.** Les seuils du programme sont calculés avec la lecture de 60 kΩ et le quantum de 5 V pour 1 024 niveaux. La tension issue du pont est conservée jusqu’à la conversion. Les codes retenus sont 512 et 640. Les gardes strictes du diagramme s’appliquent aux codes et conservent l’état aux seuils.

## Contrôle éditorial

Les deux versions couvrent les 47 questions du sujet, soit 29 pour la partie commune et 18 pour la partie spécifique. Les données à inscrire sur les documents réponses sont données en tableaux, en instructions de tracé ou par le code Arduino complété. Chaque solution du guidé est précédée d’au moins une indication.
