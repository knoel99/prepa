# BTS CIM — e51 bts cim — e51 gant bionique 3 2025 · Revue

## Périmètre et sources

Le fichier `data/sources/annales/bts_cim_e51-bts-cim-e51-gant-bionique-3_2025/sujet.txt`, lu intégralement, contient le **dossier technique DT1 à DT19**. Les rubriques A à H présentent le produit, le carter et le crochet. Les interrogations du diagramme d’expression du besoin en DT2 sont déjà renseignées. Les questions à traiter figurent dans un fascicule distinct.

Les autres fichiers consultés sont dans `data/sources/annales/`.

- `bts_cim_e51-bts-cim-e51-gant-bionique-2_2025` fournit le travail demandé TD1 à TD6 et les documents réponses DR1 à DR8. Sa page de garde énumère les trois dossiers.
- `bts_cim_e51-bts-cim-e51-gant-bionique_2025` réunit l’ensemble. La comparaison des textes page par page confirme la correspondance des deux fascicules avec cette version complète.
- `bts_cim_e51-bts-cim-gant-bionique-2025_2025` contient les *Éléments de correction*. Les calculs ont été repris à partir des données techniques et les propositions graphiques confrontées aux plans.

Il s’agit d’une rédaction directe à partir de ces documents. Aucune copie IA source propre au dossier technique n’a été fournie. Les écarts ci-dessous concernent les documents disponibles. Aucun avis n’est attribué à un jury.

## Écarts vérifiés et traitement retenu

### Q1.1 à Q1.4 — Coûts et seuil de rentabilité

**Erreur majeure de coût unitaire.** Le tableau de la page 2 des *Éléments de correction* indique 1,3333 € pour le frittage après avoir chiffré le lot à 80 €. DT11 donne 120 carters par lot. La division de 80 € par 120 donne deux tiers d’euro, arrondis à 0,667 €. La valeur exacte est conservée pour le calcul du seuil.

**Erreur majeure de coût fixe.** La droite d’injection du document de correction inclut 2 200 €, puis son calcul du seuil ne garde que la carcasse à 1 200 €. Les deux empreintes coûtent ensemble 1 000 € de plus. Le modèle affine de TD1 conduit à 3 882,353 carters à l’égalité des coûts. Le premier entier favorable est **3 883**. L’injection coûte encore 0,200 € de plus à 3 882 carters et économise 0,367 € à 3 883. À 5 000 carters, l’économie de première année est de **633,333 €**. Ce calcul suit le modèle demandé, qui répartit les coûts par pièce sans arrondir les productions à des lots entiers.

### Q2 à Q3.4 — Matériau et simulation

**Réserve de lecture.** Sur DT8, seule une partie du domaine du PP atteint 10 HV. Le croisement des graphes sélectionne une famille. Il reste à vérifier que le même grade satisfait simultanément les quatre critères. Aucun grade commercial précis n’est imposé.

**Portée de la simulation.** Les valeurs 236,9503 et 239,3751 °C sont les extrêmes de la carte DT10. L’étendue de 2,425 °C au millième borne l’écart thermique entre fronts. Elle ne mesure pas la résistance mécanique d’une soudure. Les congés, l’évent autour d’une broche et l’évidement du bossage sont des modifications proposées. Leur effet devra être vérifié. Les résultats de DT9 concernent la géométrie initiale.

### Q4.1 à Q4.4 — Outillage du carter

**Renvois décalés, incidence mineure.** La géométrie est sur DT7, le moule et le seuil sur DT9, les défauts sur DT10, l’éjection mixte sur DT11. Les deux premières solutions de DR3 et DR4 sont comparées avant de passer à la solution imposée sur DR5. L’alésage H7 pour le guidage extérieur du tube est un choix de conception. DT13 donne le diamètre extérieur g6 et l’alésage actif H5 du tube.

**Écart majeur de nomenclature en Q4.4.** La dernière ligne du tableau de correction, page 10, répète la référence du tubulaire 1 et indique deux tubulaires 2. DT11 fait apparaître deux emplacements périphériques par empreinte. Pour le moule entier, il faut **quatre tubulaires 626-2-175** sur les quatre broches Ø2 et **deux tubulaires 626-2.2-175** sur les deux broches Ø2,2. Les éjecteurs cylindriques Ø3 sont au nombre de quatre.

**Hypothèse de montage en Q4.4.** DR5 laisse la zone d’étude à compléter. Avec le dos des têtes de broches affleurant la face arrière de la semelle mobile, les 40 mm de semelle, 105 mm de tasseau, 50 mm de contre-plaque et 40 mm de porte-empreinte donnent 235 mm jusqu’au joint. La coupe A-A de DT7 ajoute 1 mm pour le trou central et 1,5 mm pour les trous de bride. Les longueurs minimales obtenues sont **236 et 236,5 mm**. Les valeurs 241,5 et 241 mm du tableau de correction ne se reconstituent pas avec ces appuis et les cotes imprimées. Dans les deux lectures, la commande porte sur des broches de **250 mm**. Les éjecteurs partent de la plaque d’éjection et demandent 162 mm. Leur origine de cotation est différente.

### Q5.1 à Q6.5 — Découpage et presse

**Contrôle des unités et des bases de calcul.** Le cas 3 de DT14 minimise la bavure. DT15 indique pour ce cas un jeu diamétral de 8 à 10 % de l’épaisseur du S235. La coupe de DT17 montre le jeu radial, deux fois plus petit. Pour le poinçon nominal Ø2,2, les limites de matrice sont 2,280 et 2,300 mm.

**Écart de pas entre deux dessins.** Les cotes de DT17 servent au bilan de matière. Le produit non arrondi de 12,14 par 32,96 vaut 400,1344 mm². Avec les 228,5 mm² utiles imposés, la perte vaut 42,894 %. Le pas de 12 mm indiqué sur DT18 est conservé pour la proposition de postes de Q7.1. La longueur totale de coupe de TD5 intervient une seule fois dans le calcul de l’effort. Le total de 44 532,960 N conduit à la presse 2.

### Q7.1 à Q7.5 — Outil et ressorts

**Ambiguïté de repérage en Q7.2.** TD6 et le texte de DR7 parlent du côté gauche. DT18 et la légende de la perspective de DR7 désignent le contour droit. La solution s’appuie sur les vues à compléter. La retenue transversale par goupille reste applicable au profil opposé. La trajectoire de Q7.4 suit la silhouette de DR8.

**Erreur numérique en Q7.5.** TD6 et DR8 imposent 2 050 N. La page 14 des *Éléments de correction* emploie par endroits 2 000 N, valeur incompatible avec la raideur qui y est affichée. Pour quatre ressorts et 8,5 mm de flèche, la raideur requise vaut **60,294 N/mm par ressort**. La référence jaune **358-16-44-60.9** donne 2 070,600 N au total. Cette vérification vaut pour la charge de Q7.5. Les 2 878,400 N estimés en Q6.3 excéderaient la force de ces quatre ressorts à cette même flèche.

## Figures et limites de restitution

Les extractions texte perdent les dessins de définition, les graphes, les couleurs des simulations et les cases des catalogues. Les PDF locaux ont permis de lire les plans DT7 et DT16, les graphes DT8 à DT10, les tableaux DT12 à DT15 et DT19, les implantations DT11, DT17 et DT18 et les supports DR1 à DR8. Aucune cote n’a été obtenue en mesurant une image à l’écran.

Les deux corrigés donnent des croquis de principe en texte, des repères de couleur et des tableaux pour reproduire les tracés sur les documents réponses. Les croquis ne sont pas à l’échelle. La position exacte des éjecteurs de Q4.2, la géométrie de l’évent, le diamètre d’ébauche de Q7.1 et la retenue du poinçon sont des propositions constructives. La cote finale Ø1 H8 est à contrôler après finition.

## Contrôle éditorial

Les deux versions suivent les sept activités et les **26 questions** du travail demandé, de Q1.1 à Q7.5 avec Q2 sans subdivision. Le guidé contient 43 indications. Le rendu local a reconnu les 26 solutions repliables et les formules des deux versions sans erreur KaTeX. Les tableaux chiffrés et les croquis utilisent des blocs de texte à chasse fixe afin de préserver leur alignement.
