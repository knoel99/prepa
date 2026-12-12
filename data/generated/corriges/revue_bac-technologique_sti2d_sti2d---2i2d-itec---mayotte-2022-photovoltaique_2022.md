# Bac technologique STI2D — STI2D - 2I2D ITEC - mayotte-2022 Photovoltaique 2022 · Revue du corrigé

*Corrigé rédigé par IA, non officiel. Signalez toute erreur.*

**Rédaction** · GPT-6.2 Sol max · vitesse standard

## Périmètre

Les deux versions ont été rédigées à partir du sujet 22-2D2IDITECLR1. Le fichier sujet.txt a été lu intégralement, depuis la page de garde jusqu’au DRS2. Pour les dessins et les valeurs absentes de l’extraction, les pages correspondantes du sujet.pdf du dépôt ont été consultées. Les exemples de corrigés ont fourni le gabarit éditorial.

La relecture couvre les 53 questions, soit 32 de la partie commune et 21 de la partie spécifique. Les parties 4 et 5 sont toutes deux corrigées pour l’entraînement. Le candidat choisit l’une des deux le jour de l’épreuve.

## Limites de l’extraction et vérification des figures

Les courbes, plans, repères et légendes ci-dessous sont partiellement ou entièrement absents de sujet.txt. Les solutions décrivent les tracés à reporter sur les documents réponses et donnent les lectures possibles sur le PDF local. Les estimations géométriques gardent la précision du dessin.

| Référence | Vérification et précision de lecture |
| --- | --- |
| DT1, Q1.1 | Les cartes confirment la classe de production solaire de la Corse et la situation du site en plaine, à proximité d’un poste source. |
| DR2, Q2.1 à Q2.3 | Le rayon 9 h–A coupe le panneau 2 de façon à laisser environ 38 % de sa longueur éclairée en coupe. Le rayon qui rase son bord bas rencontre la trajectoire du Soleil près de 10 h. Le pourcentage et l’heure sont des lectures graphiques. |
| DR3, Q2.4 et Q2.5 | La silhouette à −20° se trouve au voisinage de la tangence, à l’épaisseur du trait près. Celle à −10° est éclairée avec davantage de marge. La plage de backtracking est donnée pour la matinée représentée, dont le premier repère horaire est 9 h. |
| DR4, Q3.3 | La largeur des passages et les décrochements cotés donnent 34, 30, 26 et 11 blocs. Le cartouche du DR4 affiche « Question 3.4 ». Le plan correspond à la demande d’implantation formulée en Q3.3 dans le questionnement. |
| Schéma page 8, Q4.2 à Q4.4 | Flèche horizontale vers la droite et flèche verticale descendante sous le vent de face. Le moment de la composante horizontale en E est de sens horaire, donc négatif avec la convention retenue. |
| DR5, Q5.1 à Q5.3 | La droite passe par 0 V à 0 m·s⁻¹ et par 10 V à 50 m·s⁻¹. Sa pente fixe la tension seuil et permet de convertir un pas du convertisseur en écart de vitesse. |
| DT2, DT3, figures page 11, DR6 et DR7, Q3.4 et Q6.1 à Q6.7 | Les multiplicités, les cotes 1 559 mm, 1 046 mm et 46 mm, les associations en série et en parallèle et la mise en parallèle des blocs à l’entrée de chaque onduleur ont été vérifiées sur les schémas. |
| DTS1 et DRS1, Q A.1.1 à A.1.5 | Les lectures à 45° donnent environ 750 N pour chaque composante, 1 060 N pour la résultante et 410 N·m pour le couple par panneau. La valeur de 1 057 N utilisée en B.1 est fournie directement par l’énoncé. Le signe des composantes a été vérifié sur le schéma aérodynamique de la page 22. Le DRS1 accueille aussi le torseur de A.1.2, bien que son cartouche affiche A.1.3. |
| DTS5, Q B.3 et B.4 | Les maxima sont imprimés dans les légendes. La contrainte de von Mises est donnée en N·m⁻², ce qui conduit à 84,59 MPa. La légende des déplacements indique directement 4,317 mm. La limite élastique de 203,9 MPa indiquée par la légende est cohérente avec les 204 MPa de l’énoncé. |
| DRS2, DTS3 et DTS4, Q C.1 à C.3 | Le domaine « Acier non allié » est identifié par son trait de rappel. Les axes font apparaître le prix, la limite élastique, l’empreinte de CO₂ du recyclage et la tenue en atmosphère marine. Le DTS4 explique l’action protectrice du zinc sur ce dernier critère. |

## Choix de calcul vérifiés

- **Q1.2, Q1.4 à Q1.6.** La production arrondie de 5 700 MWh par an sert à la conversion en tep et au premier calcul d’équivalents-habitants. La moyenne de 5 680 MWh par an explicitement donnée pour le rachat sert au bilan financier. Le gain de 940 000 € tient compte de l’investissement complet et des charges récurrentes.
- **Q3.2 à Q3.4.** Les 104 blocs sont un maximum théorique calculé par quotient des surfaces. Le tracé coté et le respect des circulations conduisent à 101 blocs, puis à 11 817 modules, comme sur le DT2.
- **Q5.2 et Q5.3.** Les mots extrêmes étant explicitement associés aux bornes de tension, le calcul retient 255 intervalles entre les 256 codes. Le pas de 0,71 km·h⁻¹ suffit à vérifier la contribution du convertisseur à la précision requise.
- **Q6.7.** Les valeurs de 897 A et d’environ 638 kW sont celles de l’entrée continue de l’onduleur le plus chargé. La puissance nominale en sortie AC dépend du rendement de conversion. Le DT2 affiche par ailleurs 150 kVA dans le bloc « Poste de transformation ». Si cette valeur s’applique à chacun des trois postes, les 450 kVA cumulés présentent un écart avec les 3,78 MWc installés. La puissance évaluée à l’entrée des onduleurs découle du câblage du DR7 et des caractéristiques des modules.
- **Q A.1.2 et A.2.3 à A.2.8.** Le torseur est exprimé au point d’application P. Le rapport de la roue et vis se calcule avec 500 dents, nombre de dents de la roue complète. Les valeurs de relais de 5 330 N·m et 140 W sont appliquées aux étapes indiquées, puis la puissance disponible et le temps de retour sont comparés séparément aux exigences.
- **Q B.2 à B.5.** Le coefficient de sécurité et la flèche sont vérifiés pour le chargement de 6 871 N à 45° et l’encastrement du modèle. La conclusion sur la résistance porte sur ce cas simulé.

## Contrôle de livraison

La numérotation du questionnement est conservée, avec 53 solutions dans chaque version et au moins une indication avant chacune des solutions du guide. Le guide fait environ deux fois la longueur du brut. Les deux versions ont été contrôlées pour les en-têtes, les sections, les délimiteurs mathématiques et l’encodage UTF-8.
