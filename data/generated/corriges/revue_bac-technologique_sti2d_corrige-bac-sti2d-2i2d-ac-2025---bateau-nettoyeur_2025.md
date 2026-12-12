# Revue du corrigé — Bac technologique STI2D · 2I2D AC 2025 · Bateau nettoyeur

## Périmètre de la relecture

Le fichier demandé `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-2i2d-ac-2025---bateau-nettoyeur_2025/sujet.txt` contient les 16 pages du **corrigé 25-2D2IDACPO1C**, y compris les documents réponses. Il a été lu en entier. Certaines réponses se limitent à un renvoi vers une figure ou une grille. La revue porte sur ce document et sur les deux versions rédigées à partir de lui.

Le texte et le PDF de l’**énoncé 25-2D2IDACPO1** se trouvent également dans le dépôt, sous `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d-ac-2025---bateau-nettoyeur_2025/`. Les consignes, hypothèses et tableaux techniques ont été recoupés avec cet énoncé. Les numéros de page ci-dessous sont ceux imprimés sur les documents.

Les deux versions traitent les **35 questions** dans l’ordre du document demandé, soit 20 pour la partie commune et 15 pour la partie spécifique. Les titres des parties reprennent ceux du corrigé de 16 pages. Les questions 2.4 et 2.5 vérifient respectivement la capacité de traitement quotidienne et la réalisation de l’objectif annuel.

## Écarts qui modifient une réponse

| Question | Nature et importance | Constat et correction appliquée |
|---|---|---|
| Q3.1 | Erreur d’unité, majeure pour la grandeur demandée | La page 4 du corrigé écrit 660 kW. Le produit de 110 kW par 6 h est une énergie de **660 kWh**. La valeur de 13 860 kWh sur 21 jours reste correcte. |
| Q4.1 | Inversion de deux notes, localisée au DR3 | La ligne de l’acier, page 9 du corrigé, attribue −1 aux chocs et +1 à l’entretien. Le DT5, page 13 de l’énoncé, indique que l’acier résiste très bien aux impacts et qu’il faut surveiller la corrosion. Les deux tableaux retiennent **+1 aux chocs et −1 à l’entretien**. Le total reste de +1 et le choix de l’acier est inchangé. |
| QB.1 | Défaut du formulaire, important pour le choix du symbole | À la page 29 de l’énoncé, la colonne des symboles en B propose deux encastrements et une articulation fixe. Le symbole d’appui simple sur rouleaux manque. Le DTS4 et le DRS1 corrigé, page 14, confirment l’appui mobile en B. Les deux versions précisent quel symbole dessiner et quels mouvements cocher. |
| QC.1 et QC.2 | Erreur de donnée et d’arrondi, majeure pour la résistance | Le corrigé, page 12, emploie 0,30 W/(m·K) pour la fibre de verre. Le DTS5, page 26, donne **0,03 W/(m·K)**. Pour 3 mm, la résistance de cette couche vaut 0,10 m²·K/W. Avec les deux autres couches, le résultat est **3,85 m²·K/W**, puis **0,260 W/(m²·K)** par inversion. L’autre valeur de 3,76 m²·K/W donnerait 0,266 W/(m²·K), soit 0,27 au centième. Dans les deux cas, le seuil de 0,30 est respecté. |

## Arrondis, hypothèses et contrôles de cohérence

- **Q1.1 à Q1.4.** Les deux phrases tronquées du texte ont été vérifiées sur le DT1. Le risque financier est une projection à l’horizon 2040. L’estimation de l’exposition humaine ne permet pas de chiffrer un effet sanitaire. Le DT2 décrit la navigation, la réduction de l’empreinte carbone et la sensibilisation du public. L’accueil scientifique est documenté par la mise en situation et le laboratoire du DT3. Les 500 t visées représentent environ 0,0056 % des 8 935 200 t rejetées sur un an.
- **Q2.2 à Q2.5.** La conversion de 1,857 km/h par nœud est celle de l’énoncé. L’arrondi de la surface à 0,269 km²/h explique les 1,345 t du corrigé. Sans arrondi intermédiaire, on trouve 1,346325 t. Les 1,70 t données ensuite incluent les quatre modes, dont les filets. Sur 300 jours, le tonnage effectivement collecté est de 510 t. La capacité de traitement lue sur le DR1 est suffisante.
- **Q3.3 à Q3.5.** Le DT3 donne 12 kW pour la paire d’éoliennes. Le DR2 arrondit la puissance des hydrogénérateurs de 132,8 à 133 kW. Sur 420 h, cet arrondi ajoute 84 kWh. Le bilan du DR2 donne **70 980 kWh**, contre **70 896 kWh** en conservant les décimales.
- **Q3.6 à Q3.9.** Les 72 MWh sont une donnée distincte, imposée page 7 de l’énoncé. En Q3.8, la quantité d’énergie remplacée est bien la production embarquée, même si le corrigé la désigne par le symbole du besoin global. Le contrôle des montants donne 23 650 € avant économie, 15 480 € économisés et 8 170 € restant à payer. Le délai de 936 jours est obtenu en multipliant par 21 le quotient de 690 000 par 15 480, sans arrondir ce quotient au préalable. Le seuil se situe au cours du 45e transit. Quarante-cinq transits complets dureraient 945 jours. Le délai de **2,56 ans** suppose des transits consécutifs au rythme indiqué. Les 300 jours de collecte ne constituent pas un calendrier de transit.
- **QA.3 et QB.3 à QB.7.** Le calcul de pente reprend directement la projection horizontale cotée 7 552 mm. La portée mécanique est de 7 600 mm. Le calcul de flexion utilise la charge combinée imposée de 3,00 kN/m par profilé, qui intègre la charge d’exploitation de 1,50 kN/m. Le DRS3 vierge imprime une unité de charge linéique en ordonnée. Le moment s’exprime en **kN·m**. Son maximum vaut 21,66 kN·m. La question B.5 fournit ensuite 22 millions de N·mm, ce qui conduit à 220 MPa. Le défaut de rigidité subsiste, avec 41 mm de flèche pour une limite de 38 mm.
- **QC.3 à QC.5.** L’énoncé impose le coefficient de 0,30 W/(m²·K) dès QC.3. L’écart de QC.1 ne se propage donc pas au bilan frigorifique. La somme des apports de 69,966 W, 90 W et 925,704 W vaut 1 085,67 W. La comparaison repose sur 15,2 m² de plancher, les 17,94 m² étant la surface extérieure d’échange.

## Figures et limites de la transcription

Le texte seul ne conserve ni les traits du DR1, ni les choix en couleur du DRS1, ni les schémas du DRS2. Les deux PDF locaux permettent de lever ces ambiguïtés. Les schémas en texte donnent les constructions et l’allure des courbes sans reproduire l’échelle des feuilles originales.

| Repères | Lecture vérifiée et limite |
|---|---|
| DR1, page 7 du corrigé | Les traits de construction relient 22 h à environ 1,75 t. La précision est celle d’une lecture graphique. |
| DR2 et DR3, pages 8 et 9 du corrigé | Les cases grisées de la ligne photovoltaïque sont exclues des réponses à compléter. La comparaison des matériaux reprend l’ordre exact des cinq colonnes. |
| DTS2 à DTS4, pages 24 et 25 de l’énoncé | Les cotes, le déplacement maximal au milieu du profilé, les roulettes et l’axe côté bateau sont visibles. La déformée est interprétée avec sa légende. |
| DRS1 à DRS3, pages 14 à 16 du corrigé | La rotule en A, l’appui simple en B et le premier schéma de poutre chargée sont lisibles. Les cinq valeurs de moment ont été recalculées à partir de la formule de l’énoncé. |
| DTS5 à DTS7, pages 26 à 28 de l’énoncé | Le plan repère la paroi TH.1 et les longueurs de 2,30 m et 5,50 m. Le graphique fournit le facteur solaire de 0,15 et le tableau indique 860 W/m² à l’ouest à midi. |

**Aucune question ne reste sans réponse.** Les valeurs graphiques sont distinguées des calculs et les écarts entre les deux sources sont explicités aux questions concernées.
