# Revue du corrigé — Bac technologique STI2D 2I2D ITEC 2025 — Station de la Feyssine

## Sources et périmètre

Le fichier `sujet.txt` demandé contient les **16 pages de la grille de correction** portant le code `25-2D2IDITECME3C`. Il donne les attendus, certains calculs et des documents-réponses remplis. Les deux versions sont rédigées à partir de cette grille et de l’énoncé correspondant. Aucune copie de candidat distincte n’a été évaluée.

Les textes et les PDF consultés sont ceux des deux répertoires locaux suivants.

- **Grille de correction** — `data/sources/annales/bac-technologique_sti2d_corrige-bac-sti2d-2i2d-itec-2025---station-de-traitement-des-eaux-usees_2025/`
- **Énoncé du 10 septembre 2025** — `data/sources/annales/bac-technologique_sti2d_bac-sti2d-2i2d-itec-2025---station-de-traitement-des-eaux-usees_2025/`, code `25-2D2IDITECME3`. Les pages citées ci-dessous suivent la pagination imprimée sur 36 pages.

Les deux corrigés couvrent les **34 questions** dans le même ordre, soit 19 questions communes et 15 questions ITEC. Les tableaux et les listes restituent les réponses à porter sur DR1, DR2, DR3 et DRS1. La solution de QC.1 décrit le tracé du DRS2 et donne la mesure avec sa tolérance.

## Points de correction et de vigilance

- **Q1.2 — donnée manquante.** La grille évoque un point bas et laisse la cote sous la forme « XX ». Le DT3 ne permet ni de chiffrer l’altitude ni de classer les altitudes du bassin. La collecte est justifiée par la proximité du collecteur, conformément au DT2. L’intérêt d’un point bas est formulé comme un principe général.

- **Q1.3 — libellé imprécis, mineur.** Le DR1 corrigé emploie « surface par équivalent habitant » pour une ligne de surfaces totales. Le DR1 de l’énoncé demande des m². Les coefficients par habitant ou par kilogramme de DBO₅ ont été distingués des totaux.

- **Q2.3 et Q2.4 — convention de bilan.** Le signe négatif de la réinjection traduit les émissions évitées selon la convention de l’épreuve. La ligne (5) est intégrée une fois à chaque bilan annuel comme le prévoit le DR2. Le gain de 391 338 kg éq. CO₂ par an est rapporté au type 1.

- **Q3.2 — réponse non unique.** La grille ne fixe aucune adresse pour la deuxième borne. Le DT6 réserve la plage `172.16.50.0` à `172.16.50.255`. L’adresse proposée, `172.16.50.201`, est distincte de celle de la première borne et n’est pas indiquée comme occupée dans le dossier.

- **Q4.2 à Q4.4 — donnée imposée.** La conversion de 2 600 tr/min donne environ 272 rad/s. La consigne suivante impose 300 rad/s pour le calcul de force. La comparaison reprend les 30 200 kN donnés pour l’eau.

- **Q5.1 et Q5.2 — arrondi intermédiaire, mineur.** Le volume calculé vaut environ 0,327668 m³. La grille retient 0,328 m³, d’où 2 624 kg et 9 501 N par cornière. Sans arrondi intermédiaire, on trouve environ 2 621 kg et 9 494 N. Les deux démarches donnent environ 9,5 kN par appui.

- **Q5.3 et Q5.4 — limite importante de la conclusion mécanique.** La grille retient la dalle existante. Le calcul de 0,020 MPa sous la dalle vérifie la portance moyenne du sol pour une limite de 0,10 MPa. Aucune aire de platine ni résistance admissible du béton n’est fournie pour vérifier séparément les appuis. La capacité de la dalle est donc une hypothèse de la réponse.

- **QA.1 et QA.3 — changement de référence.** Les postes du DTS3 donnent 1 445 kg de CO₂ avant recyclage. En page 22, l’énoncé fixe 1 400 kg pour le calcul d’allègement. Les gains de 27,2 % et de 9,9 % suivent ces deux bases. Les écarts de 59 % et 54 % entre matériaux sont les indications du graphique.

- **QB.2 à QB.5 — données successives.** Le sujet impose successivement 2 rad/s, 0,25 m/s et 1,5 kW. Il redonne une poche de 150 kg pour le levage. Les 412 kg sont une capacité théorique en régime établi. Le besoin en fonctionnement normal porte sur 300 kg.

- **QC.1 et QC.2 — lecture graphique et hypothèse de vitesse.** Le tracé du DRS2 place le second point d’intersection au-delà de B. La grille admet 45 mm à 2 mm près. L’échelle 1:3 donne une course de 129 à 141 mm, soit 4,3 à 4,7 s à 30 mm/s. Seule la vitesse de sortie est indiquée. La conclusion sur la rentrée suppose la même vitesse.

- **QC.3 et QC.4 — interprétation géométrique.** Les écarts de +490 mm puis −490 mm portent sur la longueur du trajet dans les configurations simulées. La formule d’angle utilise la longueur positive de la corde reliant les deux positions de l’attache.

- **QC.5 et QC.6 — incohérence d’arrondi, mineure.** La grille affiche 638 N dans le produit qui conduit à 7 652 N. Multiplier 638 par 12 donnerait 7 656 N. Le calcul conserve 637,65 N et donne 7 651,8 N, arrondis à 7 652 N. La pression moyenne reste de 0,51 MPa.

## Figures et données absentes de l’extraction textuelle

Le texte seul omet plusieurs schémas, des légendes et des signes mathématiques. La lecture des PDF locaux a permis les vérifications suivantes.

- **DT1 à DT6, pages 10 à 13.** Les barres de 2006 à 2010 dépassent le seuil nominal. Le plan localise le Rhône, le périphérique, le collecteur et les zones d’habitation. Les traits du DT5 distinguent énergie et matière. Le DT6 précise la réservation Wi-Fi.
- **DT7, DT8 et DR1 à DR3, pages 14 à 18.** Vérification de la formule de centrifugation, des dimensions du fût et de la dalle, des cases à remplir et de la position des trois flux d’énergie. Les pages 3, 6 et 8 de la grille confirment les documents-réponses.
- **DTS3 à DTS5, pages 29 et 30.** Les quatre échelles de von Mises culminent à 227, 117, 74,9 et 50,2 MPa pour les épaisseurs de 5, 7, 9 et 12 mm. Les deux dernières respectent 85 MPa.
- **DTS6 à DTS10, pages 31 à 34, et DRS1 à DRS2, pages 35 et 36.** Contrôle du rapport de réduction, de la différence d’altitudes entre 176,22 m et 165,82 m, des cinq exigences du cycle, des longueurs du câble et du pivot en C. La mesure de la course repose sur le tracé et la tolérance de la page 15 de la grille.
- **Pages 25 et 26.** La formule du cosinus, les bras de levier de 300 et 25 mm et les 36 surfaces de 420 mm² ont été vérifiés sur les figures.

## Contrôles de forme

Chaque version comporte 34 titres de question et 34 sections de solution. Le brut ne contient aucun encadré pédagogique. Le guidé propose 53 indications, avec au moins une indication avant chaque solution, des rappels de cours et un bilan des cinq exigences du dégrilleur. Il représente environ 1,95 fois la longueur du brut en caractères.

Les délimiteurs mathématiques sont appariés et chaque ligne de calcul porte une seule relation. Le rendu local en mode strict de KaTeX a validé les 64 expressions du brut et les 89 du guidé. Le lecteur du dépôt affiche les 34 solutions repliables et les 53 indications du guidé. Les tableaux numériques utilisent des colonnes de texte alignées pour préserver leur lisibilité dans ce lecteur.
