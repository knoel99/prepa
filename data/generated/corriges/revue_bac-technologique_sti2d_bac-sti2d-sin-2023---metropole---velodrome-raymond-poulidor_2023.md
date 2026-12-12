# Bac technologique STI2D — Bac STI2D SIN 2023 - Métropole - Vélodrome Raymond Poulidor 2023 · Revue

## Sources et périmètre

Relecture des deux corrigés au regard de l’énoncé 23-2D2IDSINME1. Le fichier `sujet.txt` a été lu en entier, y compris les documents techniques et les documents réponses. Les figures et les expressions mathématiques perdues à l’extraction ont été vérifiées dans le `sujet.pdf` du même dossier. Les numéros de page ci-dessous sont ceux imprimés dans le sujet. Le dossier fournit l’énoncé et ses annexes. Le contrôle porte sur la cohérence avec cet énoncé.

## Éléments graphiques absents ou incomplets dans le texte

| Questions | Limite de l’extraction texte | Lecture du PDF et traitement |
|---|---|---|
| Q1.4 | Le sens de la flèche et la position du cycliste sont portés par le DR2 (p. 21). | Le cycliste est à droite du centre $O$. La tangente est verticale et la flèche de parcours impose le sens vers le haut. Le report précise son origine et sa longueur de 4,25 cm. |
| Q1.5 | La coupe (p. 6) et les limites angulaires du DT2 (p. 13) sont incomplètes. | Les 7 m sont mesurés sur la pente. Le calcul par le sinus donne 40,0°, dans l’intervalle de 39,39° à 40,39°. |
| Q2.1 à Q2.3 | Les valeurs et libellés figurent dans les images des DT2 à DT4 (p. 13 à 15). | Masse surfacique de 2,17 kg/m², surface de toile de 11 158 m², projection de 7 200 m² et présence du vent et de la neige dans le diagramme de contexte. |
| Q3.1 et Q3.4 | La racine et son argument sont perdus p. 9. Les portes et les croix de pression du DR3 sont graphiques (p. 22). | La loi de vitesse utilise la racine de $2p_{\mathrm{rel}}/\rho_{\mathrm{air}}$. Les trois étapes à compléter du sas portent respectivement une, trois et trois croix, sous l’hypothèse d’équilibrage du document. |
| Q5.1 et Q5.2 | Les trajets de l’air et les branches de décision sont omis dans les DR5 et DR6 (p. 24 et 25). | Le chemin sec aboutit au dôme via le ventilateur 2. La branche de régénération passe par le réchauffeur et rejette l’air humide via le ventilateur 1. Le test strict de désactivation donne OUI, NON, OUI pour l’activation. |
| QA.2 | Les fiches des trois modèles sont intégrées à une image du DTS2 (p. 34). | La SS3 est de classe A à quatre fils, avec fixation par collage ou vis d’appui. La SS6, également de classe A, est prévue pour un tuyau. |
| QB.1 et QB.2 | Le schéma du DRS2 et les positions des repères disparaissent (p. 41). | Les fonctions A à E et les signaux F à I sont associés aux blocs et aux liaisons du schéma, puis donnés dans leur ordre de report. |
| QB.3 et QB.5 | L’extraction perd des opérateurs p. 28 et p. 40. | Les expressions reliant température, courant et code ont été relues. Dans la relation du CAN, le courant est décalé de 4 mA avant d’appliquer le coefficient. |
| QC.1 et QC.3 | Le tableau de câblage du DTS5 est une image (p. 37). | Les voies d’humidité vont de 13 à 18. La ligne du DRS3 utilise donc l’indice de zone augmenté de 12. La commande D0 est active à 1. |
| QD.4 | Les branches VRAI et FAUX du dernier test sont graphiques dans le DRS5 (p. 44). | Après l’acquisition sur sept secondes, le test du nombre de chocs et ses deux issues sont placés dans les cases du DR indiquées. |
| QE.1 et QE.2 | Les deux tableaux de durées du DTS7 sont absents du texte (p. 39). | À 30 images/s et en 1 280 × 1 024 pixels, 1 TB donne 14 jours en H-264 et 8 jours en MPEG-4 pour une caméra. Le H-264 sur 2 TB donne 28 jours pour une caméra. |

Les réponses aux figures sont données sous forme de consignes de tracé, de liaisons à repasser ou de cases à renseigner. Elles reprennent les repères des documents réponses consultés dans le PDF.

## Points d’interprétation et de vigilance

| Questions | Constat et choix de correction |
|---|---|
| Q3.3 | Les 60 000 m³/h sont explicitement demandés pour le gonflage indépendamment des fuites. Le calcul ajoute donc le débit de fuite évalué en Q3.2. Les 24 000 m³/h du schéma p. 11 appartiennent au bilan de débits présenté pour la déshumidification. |
| Q4.2 | Le point de rosée de la zone 4 est déjà donné à 7,0 °C dans le DR4. Le DT7 passe de 20,2 à 20,4 °C alors que l’air de la zone 4 est à 20,3 °C. Le report conserve la valeur fournie et complète les deux cases demandées. |
| QA.3 | Le DTS2 imprime le terme de température sans valeur absolue. L’application littérale donne ±0,140 °C à −5 °C. La convention usuelle de classe A avec la valeur absolue donne ±0,160 °C pour ce point. Les deux écritures donnent ±0,196 °C à 23 °C, valeur retenue pour le cahier des charges. |
| QB.7 | La relation du CAN impose une partie entière. La borne retenue pour la quantification est donc un pas, ajouté à la tolérance du capteur. La validation de ±0,3 °C est limitée aux deux contributions demandées. |
| QC.1 | Le DRS3 prescrit la forme du calcul et l’exercice demande le décalage de broche. La fonction `lectureEntreeAnalogique` n’est pas définie en détail. Si elle renvoie le code brut, la conversion en température se déduit de QB.5 par la division par 81,9 et l’ajout de la borne basse de −10 °C. La conversion en humidité exigerait aussi les bornes d’étalonnage propres à l’hygromètre. |
| Q5.2, QC.3 et QC.4 | Le DR6 et le DRS4 imposent le minimum des points de rosée, ainsi qu’un test strict de désactivation. Les réponses suivent ces consignes. En QC.4, un contre-exemple montre que cette décision globale peut ignorer une condensation locale quand deux zones ont des points de rosée différents. Le critère par zone est proposé dans cette conclusion. |
| QD.2 et QD.4 | Le dernier losange du DRS5 utilise un seuil inclusif. Trois chocs comptés dans la fenêtre suffisent. |

## Contrôle de cohérence

Les deux versions couvrent les 20 questions de la partie commune et les 22 questions de la partie spécifique, dans l’ordre de l’énoncé. Les valeurs structurantes concordent entre les versions.

- La résultante de pression de 2,16 MN dépasse le poids d’environ 238 kN.
- Le débit total d’environ 84 845 m³/h appelle trois appareils de 30 000 m³/h à 300 Pa.
- Les codes 0, 1 638 et 4 095 correspondent à −10 °C, 10 °C et 40 °C. La borne d’erreur à 23 °C est d’environ 0,208 °C.
- Les 28 jours par caméra sur 2 TB correspondent à 3,5 jours pour huit caméras. Cette durée couvre les trois jours demandés.
