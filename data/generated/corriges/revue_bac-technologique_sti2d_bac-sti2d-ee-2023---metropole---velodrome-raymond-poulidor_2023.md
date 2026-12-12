# Revue — Bac technologique STI2D — Bac STI2D EE 2023 - Métropole - Vélodrome Raymond Poulidor 2023

## Périmètre

Rédaction originale à partir de l’intégralité de `sujet.txt` pour l’épreuve 23-2D2IDEEME1 du 21 mars 2023, dossiers techniques et documents réponses compris. Le `sujet.pdf` du même répertoire a servi à vérifier les éléments graphiques absents ou incomplets dans l’extraction. Les numéros ci-dessous sont ceux imprimés sur le sujet.

Les deux versions traitent les 48 questions dans leur ordre d’origine, soit 20 en partie commune et 28 en partie spécifique. Les réponses graphiques décrivent le tracé à reporter avec ses repères, son sens et, le cas échéant, sa longueur ou sa couleur.

## Limites de l’extraction et lectures du PDF

| Questions | Élément absent ou partiel dans `sujet.txt` | Vérification et traitement |
|---|---|---|
| Q1.4 | La trajectoire et la flèche de parcours ne sont pas restituées. | DR2, p. 21. Le rayon vers le cycliste est horizontal et la tangente est orientée vers le haut. La longueur de 4,25 cm se calcule avec l’échelle donnée dans le texte. |
| Q1.5 | L’extraction ne représente ni le triangle coté ni les valeurs du bloc « Piste ». | Coupe p. 6 et DT2 p. 13. La largeur de 7 m est la longueur inclinée. L’intervalle du DT2 va de 39,39° à 40,39°. |
| Q2.1 à Q2.3 | La masse surfacique, la valeur de la surface projetée et les libellés du diagramme de contexte sont dans les figures. | DT2 à DT4, p. 13 à 15. Masse surfacique de 2,17 kg·m⁻², toile de 11 158 m² et projection de 7 200 m². Le vent et la neige figurent dans la branche « Météo ». |
| Q3.1 | Seule la lettre V est extraite de la formule. | Page 9. La relation sous le radical est le quotient de deux fois la surpression par la masse volumique de l’air. |
| Q3.4 | L’extraction conserve les intitulés des étapes et perd l’état des portes ainsi que les symboles de pression. | DR3, p. 22. Les niveaux à reporter aux étapes 2, 3 et 4 sont respectivement la pression extérieure, la pression du dôme et la pression du dôme, dans le modèle d’équilibrage du document. |
| Q5.1 | Le diagramme de blocs internes est absent. | DR5, p. 24, confronté au principe du DT8, p. 19. Les deux veines sont suivies jusqu’au Ventilateur2 vers le dôme et au Ventilateur1 vers l’extérieur. Les couleurs choisies dans le corrigé sont une convention de report. |
| Q5.2 et Q5.3 | Le tableau des cas est lisible, mais le losange et ses branches sont absents. | DR6, p. 25. Le test strict porte sur le minimum du sol et le minimum de condensation majoré de 5 °C. La branche vraie désactive la roue. La comparaison sur les minima suit le document, tandis que le contrôle local de Q4.2 compare les températures zone par zone. |
| QA.2 à QA.6 | Les caractéristiques du générateur, les repères de la chaîne et le rendement des poulies-courroie sont en image. | DTS2, p. 32, et DRS1, p. 40. Débit unitaire de 30 000 m³·h⁻¹ sous 300 Pa, puissances de 12,41 kW et 11 kW, rendement de transmission de 0,93. Les cadres du DRS1 sont remplis dans l’ordre de la chaîne. |
| QA.7 à QA.9 | La table de codification du capteur et le total du relevé électrique sont absents. | DTS3 et DTS4, p. 33. La référence correspond à la plage préréglée de 0 à 300 Pa et au courant de 4 à 20 mA. Le bilan de soufflerie est de 51 542 kW·h sur 365 jours. |
| QA.10 à QA.12 | La puissance apparente et la courbe de consommation du groupe ne sont pas restituées. | DTS5, p. 34. L’alternateur est donné pour 100 kVA. À 6 % de charge, la consommation est lue à environ 7,5 L·h⁻¹. L’autonomie estimée de 147 h repose sur cette lecture graphique et suppose le réservoir de 1 100 L plein. |
| QB.3 à QB.8 | Les deux schémas hydrauliques sont absents et seule la description des symboles du DTS8 reste en texte. | DTS8, p. 36, et DRS2–DRS3, p. 41. Les schémas donnent la pression de 50 bar, la position des organes, les trajets actifs à la montée et à la descente ainsi que la commande de secours. |

## Conventions de calcul et points contrôlés

- **Q4.2.** Les deux températures de condensation demandées sont lues au DT7. Pour la zone 4, à 20,3 °C, on reprend les 7,0 °C déjà fournis au DR4. Les comparaisons donnent OUI, NON, OUI, OUI, OUI, OUI dans l’ordre des zones.
- **QA.4.** Le DT5 de la partie commune indique 12,19 kW pour le PKE420K. Le DTS2 désigné en partie spécifique indique 12,41 kW. Les réponses aux repères du DRS1 utilisent la valeur du DTS2.
- **QC.5.** L’uniformité de 0,71 satisfait le seuil de 0,70. La moyenne simulée de 994 lx présente un déficit de 6 lx par rapport à l’exigence de 1 000 lx. La comparaison repose sur les seuils tels qu’ils sont donnés dans le sujet.
- **QC.7.** L’estimation de 58 441 kW·h et 9 701,89 € par an suppose le recouvrement intégral des 1 958 h ensoleillées avec des heures d’allumage évitables, une consommation horaire moyenne représentative de ces heures et une facture proportionnelle à l’énergie. Le sujet donne 89 542 kW·h comme consommation annuelle de référence. Une extrapolation du scénario à 1 000 lx pendant 3 000 h donnerait 206 760 kW·h, d’où l’importance de s’appuyer sur la consommation annuelle fournie pour ce calcul.

## Vérifications des fichiers

Numérotation et ordre comparés au texte source. Les deux versions contiennent chacune 48 solutions, le guidé contient 63 indications et sa taille est d’environ 2,12 fois celle du brut. En-têtes, sections obligatoires, encodage, délimiteurs de mathématiques et unicité de la relation dans chaque ligne de bloc vérifiés. Les applications numériques ont été recalculées à partir des données du dossier.
