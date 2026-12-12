# Revue du corrigé — Bac technologique STI2D, ITEC, Nouvelle-Calédonie 2023

## Périmètre de la relecture

Le fichier `sujet.txt` demandé contient les quatorze pages du **corrigé abrégé 23-2D2IDITECNC1C**, documents réponses compris. Certaines solutions y sont réduites à un renvoi ou à une image. La relecture porte sur ce document et sur les deux nouvelles rédactions. Il n’y a pas de copie de candidat à noter.

Les pièces suivantes ont été consultées dans le dépôt.

- `data/sources/annales/bac-technologique_sti2d_corrige---bac-sti2d---innovation-technologique-et-eco-conception---nouvelle-caledonie-2023_2023/` contient le texte de référence et le PDF du corrigé. Les pages 6 à 9 et 11 à 14 ont permis de vérifier les tableaux, le chronogramme et le dessin de la vis.
- `data/sources/annales/bac-technologique_sti2d_bac-sti2d---innovation-technologique-et-eco-conception---nouvelle-caledonie-2023_2023/` contient le texte et le PDF de l’énoncé **23-2D2IDITECNC1**. Les repères de pages utilisés ci-dessous sont ceux imprimés sur le sujet. Les deux documents traitent du centre de tri multiflux de Morsbach et utilisent les mêmes numéros de questions et de documents réponses.

Les **31 questions** se répartissent en 21 questions communes (4, 4, 9 et 4) et 10 questions spécifiques (4 et 6). Les réponses des DR1 à DR4 et DRS1 à DRS3 sont intégrées aux solutions. Les valeurs publiées dans un tableau ont été distinguées des mesures approximatives sur un graphique.

## Écarts de fond et corrections apportées

- **1.3 et 1.4 — Portée du bilan, précision importante.** Le DT3 compare la consommation d’énergie non renouvelable de deux collectes sur 50 ans. Le crédit de production de 1 250 000 équivalents-jours dépasse les 400 000 du transport. Le solde de −850 000 ne démontre pas que le centre entier est autonome en énergie. Le gain face à la collecte classique est d’environ 2 800 000 équivalents-jours.

- **2.2 et 2.3 — Hypothèses successives, sans erreur de calcul.** La majoration de 25 % s’applique aux 1 384 sacs donnés, d’où 1 730 sacs. La valeur de 1 800 est ensuite imposée pour étudier la cadence. L’écartement de 1,5 m sur la figure 2 sépare deux sacs orange. Le pas de 510 mm intervient dans l’étude de la vis.

- **3.7 à 3.9 — Fiabilité, correction majeure.** Le bit de parité vaut 0. La parité paire détecte une inversion isolée parmi les données et la parité, mais deux inversions peuvent passer inaperçues. La bonne interprétation de l’ordre reçu ne suffit pas à garantir toute transmission.

- **4.3 et 4.4 — Conversion, erreur chiffrée.** Le produit de 48 575 kWh par 80 g/kWh donne 3 886 000 g, soit 3,886 t de CO₂ par an. La mention de plus de quatre tonnes en conclusion du corrigé abrégé est erronée.

- **4.4 — Conclusion économique, correction majeure.** Aucun tarif d’achat de l’électricité consommée par le site ni aucune durée de vie des matériels ne sont fournis. Les affirmations sur l’écart entre tarifs et la durée de vie inférieure à 16 ans ont été écartées. Les 9 229,25 € annuels sont une recette brute. Le retour simple de 16,25 ans suppose une production et un prix constants, hors frais.

- **A.1 — Cinématique, contradiction majeure.** Le DRS1 rempli coche notamment « Hélicoïdal » pour la vis par rapport à l’auge et « Rotation » pour les sacs par rapport à l’auge. Le croquis de A.2, la phrase de A.1 et le DTS6 décrivent une vis qui tourne sur place et des sacs entraînés en translation. Les deux solutions retiennent ce modèle cohérent.

- **B.1, B.2 et B.4 — Approximation numérique, écart mineur.** Pour le cylindre de diamètre 0,60 m et de longueur 8 m, le volume vaut environ 2,262 m³. Avec les constantes imposées, le poids est de 44 379,4 N et la composante axiale de 22 189,7 N. Les valeurs de 45 000 N et 22 500 N du document sont des approximations plus grossières. En conservant les valeurs non arrondies, le couple vaut 1 801,116 N·m, ce qui justifie les 1 800 N·m du DRS3.

- **B.5 et B.6 — Dimensionnement, précision importante.** La marge de vitesse est d’environ 4,8 % par rapport au seuil. En couple, la réserve idéale est d’environ 606 N·m. Les frottements, le glissement et le démarrage justifient cette réserve, sans permettre de chiffrer le couple réel en charge.

## Figures et limites de lecture

- **Q1.2 et Q1.3 — Figure 1, DT3 et DR1.** Le lien entre l’usine de méthanisation et le camion se lit sur la figure 1 du sujet, page 3. Les graduations espacées du DT3, page 10, donnent des estimations. Les valeurs du DR1 corrigé, page 6 du document de référence, servent de repères pour ces lectures.
- **Q3.2 à Q3.9 — DT6, figure 4, DR2 et DR3.** Les blocs du DT6 disparaissent de l’extraction. Le PDF, page 12, confirme l’adresse de diffusion `0x00`, l’adresse `0x30` de la chaîne n° 3 et les données `0x01` et `0x11` pour la trappe orange. La figure 4 et le DR3, pages 7 et 17, donnent l’ordre des bits et la durée de 104,16 µs. Les huit bits temporels `10001000` deviennent `00010001` du bit 7 au bit 0. L’arrivée d’un sac bleu explique la fermeture de la trappe orange en Q3.9. Le numéro de chaîne est alors précisé par l’énoncé.
- **Q4.1 et Q4.2 — DT7 et DT8.** Les tableaux en image des pages 13 et 14 permettent de distinguer le rendement du module standard, la part des besoins évoquée dans la présentation et l’énergie alternative simulée. La somme des douze productions mensuelles confirme les 48 575 kWh de la ligne annuelle. Le rendement de 14,4 % n’est pas réappliqué à cette énergie.
- **QA.1 et QA.2 — DRS1, DTS5, DTS6 et DTS8.** La case « Aucun » du couple vis/sacs ne décrit pas leur mouvement relatif global. L’interprétation hélicoïdale suppose une avance d’un pas par tour et des sacs sans rotation propre. Un glissement ou un roulement réel rend ce mouvement plus complexe. La réponse A.2 est vide dans le texte extrait. Le dessin de la page 11 du corrigé, la photographie de la page 20 du sujet et les symboles de la page 26 permettent de restituer en texte le pivot côté entraînement et l’extrémité libre. Il s’agit d’un schéma de principe.
- **QA.3 — DTS1 et DTS2.** Les domaines du matériau, page 23, couvrent plusieurs nuances. La masse volumique proche de 7 800 kg/m³ et le coût voisin de 5 €/kg sont des ordres de grandeur graphiques. La résistance à la corrosion est un critère de l’énoncé, sans échelle quantitative sur ces deux diagrammes.
- **QA.4 — DTS3 et DTS4.** Les repères de la page 24 et le corrigé retiennent 15,63 MPa et 0,4926 mm. La reproduction en niveaux de gris ne permet pas d’attribuer ces deux valeurs avec certitude aux maxima absolus de tout le maillage. Les bornes hautes des légendes, 20,83 MPa et environ 0,657 mm, restent elles-mêmes inférieures aux limites de 172,4 MPa et 2 mm. La validation de l’auge ne dépend donc pas du choix entre ces lectures.
- **QB.3 et QB.5 — DRS2 et DRS3.** Le tracé de la page 13 du corrigé donne environ 0,30 m/s pour 3,87 rad/s. Le pas de 0,510 m et la vitesse de sortie de 37 tr/min donnent par calcul 0,3145 m/s, soit 0,31 m/s au centième. Les deux lignes du DRS3 sont conformes, comme l’indiquent les mentions « non » barrées dans le PDF.

## Contrôles de forme

Les deux versions reprennent les mêmes repères de Q1.1 à QB.6. Chaque question possède sa solution. Le guide place une ou deux indications avant la solution et répartit les rappels de cours par thème. Les formules ont été vérifiées avec KaTeX en mode strict. Chaque bloc mathématique contient une seule relation. Les schémas et les tableaux sont intégrés au Markdown.
