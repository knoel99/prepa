# BTS CIM — Gant bionique 2025 · Revue du corrigé E4

## Périmètre de la relecture

La source demandée, `data/sources/annales/bts_cim_e4-bts-cim-gant-bionique-2025-4_2025/sujet.txt`, a été lue en entier. Elle porte le titre « Éléments de correction ». Son PDF comporte dix pages physiques, malgré des pieds de page numérotés sur douze. Il s’achève sur le schéma de la Q36. Les deux rédactions couvrent les **36 questions dans les cinq problématiques**. La revue porte sur les écarts entre pièces du dossier et sur les choix de rédaction. Aucune copie de candidat n’a été évaluée.

Les formulations et les données ont été contrôlées dans les deux dossiers complémentaires du même sujet E4, session 2025, présents sous `data/sources/annales/`.

| Dossier | Contenu vérifié |
|---|---|
| `bts_cim_e4-bts-cim-gant-bionique-2025-2_2025` | Travail demandé TD1 à TD8 et documents réponses DR1 à DR5, en texte et en PDF |
| `bts_cim_e4-bts-cim-gant-bionique-2025-3_2025` | Dossier technique DT1 à DT16, cahier des charges, tableaux, abaques, cotes et schémas |

## Figures et limites de l’extraction

Plusieurs lignes du texte de référence ne contiennent qu’un numéro. La page 6 ne livre que son pied de page. Le PDF local permet de retrouver les données suivantes.

| Questions | Page du PDF des éléments de correction | Traitement |
|---|---:|---|
| Q3 et Q4 | 2 | Calcul d’allongement rétabli. Le tracé du tendon artificiel sur DR1 donne les estimations de 135 et 45 mm, soit une reprise de 90 mm. Les longueurs restent des mesures graphiques. |
| Q7 à Q10 | 3 | Colonnes des croix relues sur l’image. Pas et angle vérifiés au DT9. Rendement lu sur le DT10 à la courbe de frottement 0,005. Le couple de 5,03 mN·m correspond à l’entraînement de la vis. |
| Q15 à Q20 | 4 et 5 | Tableau des quatre moteurs et projections du point de fonctionnement reportés dans les réponses. Les lectures de 6 850 tr/min et d’environ 2,1 A sont approchées. Le calcul du courant donne 2,07 A. |
| Q21 | 6 | Les coupes C-C et I-I et la vue de bout sont transposées en schémas de principe et indications de tracé. Ces schémas en texte ne sont pas à l’échelle du DR3. Les arrêts de bagues, les jeux, le patin et son maintien sont des propositions constructives. Aucune longueur de vis autotaraudeuse n’est imposée sans cote d’engagement. |
| Q27 et Q28 | 8 | Les fronts des voies A et B et les quatre entrées de commande ont été relus pour chacune des trois phases. Les deux questions, regroupées sur l’image, ont chacune leur solution. |
| Q31 et Q32 | 9 | Algorigramme transcrit en pseudo-code avec les branches du DR4. Lecture de 0,75 kΩ à 20 N sur le graphe logarithmique du FSR, confirmée par le DT15. |
| Q33 à Q36 | 10 | Le schéma du suiveur, absent du texte de correction, est fourni par le DT15. Sur le DR5, les deux résistances de rappel de 56 kΩ concernent les poussoirs et sont indépendantes du pont de mesure de force. |

## Écarts de fond et décisions

| Repère | Importance | Constat et traitement |
|---|---|---|
| Q6 | Majeure | Le DT8 donne une **résistance à la traction** de 3,6 GPa. Les éléments de correction l’assimilent à la limite élastique. La contrainte de 76,4 MPa se calcule indépendamment de cette assimilation. La conclusion sur la tenue élastique est explicitement conditionnelle. |
| Q7 | Mineure | Le DT8 cite la rigidité de la vis classique. La grille de correction laisse cette case vide. Les deux versions reproduisent la grille et signalent cette autre lecture. Le choix de la vis à billes reste inchangé. |
| Q15 | Mineure | Le DT13 donne 14 100 tr/min à vide pour le SR 1016 012, contre 14 000 sur le tableau corrigé. La valeur de la fiche est retenue. Les deux valeurs échouent au critère de présélection à 6 200 tr/min. |
| Q21 | Majeure pour le montage | Le dessin de correction suggère Ø2 H7/p6 sur le moteur. Le DT14 spécifie un arbre Ø2 avec écarts de −0,009 à −0,004 mm. Un alésage Ø2 H7 laisse du jeu sur cet arbre. La solution proposée conserve l’arbre de série et ajoute un blocage du moyeu par collage de retenue. L’emmanchement Ø3 H7/p6 côté vis est conservé. |
| Q26 | Majeure pour l’étalonnage | La question impose 155 tours moteur pour 75 tours de vis. Avec le rapport 21/40, on compterait environ 142,86 tours moteur et 73 143 impulsions par voie. La réponse attendue de **79 360 impulsions par voie** suit les 155 tours explicitement imposés, en signalant l’incompatibilité avec la Q12. |
| Q28 | Ambiguïté de la table | Dans le DT16, la dernière ligne de freinage rapide recouvre une combinaison de la ligne de freinage lent. Le tableau conserve X pour PHASE en freinage lent conformément au DR4 corrigé. Choisir PHASE à 1 pendant cette phase évite la combinaison ambiguë. |
| Q31 | Convention de seuil | Les inégalités du TD7 excluent les égalités. Le DR4 préimprime un test strict et le corrigé poursuit avec des tests stricts. Les codes 828, 796, 767 et 736 sont donc affectés au palier inférieur. Le préfixe des valeurs de PORTB est reproduit selon le document, sans supposer une syntaxe de langage particulière. |

## Contrôles numériques

- **Q3 à Q6.** Sans arrondir la section, l’allongement vaut environ 0,922 mm et la contrainte 76,4 MPa. Le document donne 0,923 mm et 76,5 MPa. La réservation de 1 mm pour l’allongement conduit à 136,5 mm avec la majoration. La partie suivante impose 150 mm.
- **Q8 à Q14.** L’angle vaut environ 7,26° et le rendement graphique retenu est 0,95. Les 75 tours en 1,5 s nécessitent 3 000 tr/min à la vis. La vitesse moteur calculée de 5 714,3 tr/min est arrondie par excès. Le couple moteur de 2,76 mN·m utilise bien les 5 mN·m imposés par le TD3.
- **Q22 à Q24.** Les 6,5 A·s fournis en 18 s donnent environ 0,36 A. Le dimensionnement se fonde sur les 0,40 A prescrits après essais. La RRC2054 fournit 3,45 A·h pour un besoin de 3,2 A·h et occupe 143,99 cm³.
- **Q32 à Q35.** La résistance théorique de 3 kΩ donne exactement 4 V pour la lecture retenue du capteur. Les deux valeurs E12 adjacentes donnent respectivement 3,91 et 4,07 V. Seule la valeur de 2,7 kΩ respecte le plafond avec les valeurs nominales du dossier.
