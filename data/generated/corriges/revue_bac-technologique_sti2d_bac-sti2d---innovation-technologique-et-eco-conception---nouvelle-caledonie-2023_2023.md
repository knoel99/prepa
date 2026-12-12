# Revue — Bac technologique STI2D, Innovation Technologique et Eco-Conception, Nouvelle Calédonie 2023

## Périmètre

Les corrigés ont été rédigés à partir de la lecture intégrale de `sujet.txt`, puis vérifiés sur le `sujet.pdf` local de l’épreuve 23-2D2IDITECNC1. Les deux versions suivent les 31 questions dans l’ordre, dont 21 pour la partie commune et 10 pour la partie spécifique. Les numéros de page ci-dessous sont ceux imprimés sur le sujet.

## Limites de la transcription et lectures sur le PDF

| Questions | Document à consulter | Lecture ou méthode retenue |
| --- | --- | --- |
| Q1.2 | Figure 1, p. 3 | La flèche de l’usine de méthanisation vers le camion désigne le biométhane. |
| Q1.3 et Q1.4 | DT3, p. 10, et DR1, p. 15 | La transcription omet les barres du graphique. La lecture du PDF donne environ 1,94 million et 0,42 million d’équivalents-jours pour le transport classique et multiflux. Le DR1 fournit le crédit de production multiflux de −1,25 million. Les totaux gardent la précision d’une lecture graphique. |
| Q2.3 et Q2.4 | Figure 2, p. 5, et DT5, p. 11 | L’écart de 1,5 m entre deux sacs orange et la référence du modèle 1 figurent sur le croquis. On compare la vitesse imposée, calculée avec cet espacement, à l’avance nominale calculée à partir du pas de la vis. |
| Q3.1 à Q3.3 | DT1, p. 9, DT4, p. 11, et DT6, p. 12 | Les figures précisent la relation entre trappes et filières. Le diagramme DT6 donne l’adresse de diffusion `0x00`, l’adresse `0x30` de la chaîne 3 et la donnée `0x01` d’ouverture de sa trappe orange. |
| Q3.4 à Q3.9 | Figure 4, p. 7, et DR3, p. 17 | La transcription reproduit la durée de 104,16 µs et les intitulés du tableau. Le PDF donne l’ordre des bits et la suite temporelle 1 0 0 0 1 0 0 0. Le corrigé indique les cases à entourer, le niveau de parité à tracer et les valeurs à ranger dans le tableau. |
| Q4.1 à Q4.3 | DT7–DT8, p. 13–14, et DR4, p. 18 | Les tableaux du PDF donnent 15 % de rendement pour les modules standard et 48 575 kWh d’énergie AC annuelle. Le schéma DR4 donne 96 % pour le second convertisseur. Sa fonction et les flux à inscrire sont décrits en texte. |
| Q A.1 et Q A.2 | DTS5, p. 25, et DTS8, p. 26 | Le croquis fixe l’axe des mouvements et le tableau fournit le symbole du pivot. Le schéma cinématique est donné sous forme d’un graphe textuel avec la position du pivot à reporter. |
| Q A.3 et Q A.4 | DTS1–DTS4, p. 23–24 | Les cartes de matériaux donnent des plages par famille. Les échelles de simulation indiquent la limite d’élasticité de 172,4 MPa, le maximum global de contrainte de 20,83 MPa et le déplacement maximal d’environ 0,657 mm. |
| Q B.1 et Q B.2 | DTS7, p. 26 | Le diamètre de 0,60 m et la longueur de 8 m sont cotés sur le dessin. Les calculs utilisent le cylindre complet et la composante du poids dirigée vers le bas de la pente. |
| Q B.3 à Q B.5 | DRS2, p. 28, et DTS6/DTS9, p. 25 et 27 | La transcription omet la droite du DRS2. À 3,87 rad·s⁻¹, elle donne environ 0,29 m·s⁻¹. Le calcul avec le pas nominal donne une valeur différente, détaillée ci-dessous. |

## Points vérifiés et choix de correction

- **Q2.1 et Q2.2.** Le volume sphérique donne environ 1 375 sacs dans 90 m³ si le calcul conserve les décimales. Les 1 384 sacs indiqués sont cohérents avec un volume arrondi à 0,065 m³. Les deux versions appliquent la majoration à la référence explicite du sujet et obtiennent 1 730 sacs. Le nombre de 1 800 est repris comme donnée pour la cadence.
- **Q3.9.** L’octet `0x11` ferme la trappe orange lors du passage d’un sac bleu. Le code `0x03` correspond à l’ouverture de la trappe bleue. La conclusion porte sur cette commande et sur les erreurs détectables par une parité paire.
- **Q4.2 à Q4.4.** Le calcul prend directement l’énergie AC annuelle du DT8. Le temps de retour de 16,3 ans est un retour simple aux conditions fixées par l’énoncé. Les 3,9 tonnes de CO₂ évitées par an correspondent à la production électrique de référence substituée en fonctionnement.
- **Q A.3.** L’énoncé demande de tenir compte de la corrosion et les deux cartes portent sur la masse volumique, le prix et la dureté. L’inox est retenu pour l’usage avec des déchets humides. L’acier faiblement allié est aussi situé sur les cartes pour expliquer l’intérêt du compromis coût–dureté. La justification reste au niveau des familles de matériaux.
- **Q B.3 à Q B.5.** Le DRS2 a une pente voisine de 0,075 m par radian, tandis que le pas de 0,510 m du DTS9 correspond à environ 0,081 m par radian. Le DRS3 conserve la lecture graphique de 0,29 m·s⁻¹. À un dixième de m·s⁻¹, elle est voisine de la vitesse nominale de 0,3145 m·s⁻¹. La valeur nominale, vérifiée par le calcul, fonde la conclusion de conformité en vitesse. En couple, le calcul au pas nominal donne environ 1 800 N·m, et celui tiré de la pente du DRS2 environ 1 660 N·m. Le couple disponible de 2 407 N·m dépasse ces deux estimations.

## Contrôles de forme

La revue porte sur la numérotation, la présence d’une solution par question dans chaque version, les indications avant les solutions du guide et le format des blocs mathématiques. Les lectures approximatives sont signalées au point où elles interviennent dans le raisonnement.
