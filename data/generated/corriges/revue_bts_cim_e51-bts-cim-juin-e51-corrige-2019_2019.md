# BTS CIM — e51 bts cim juin — e51 corrige 2019 2019 · Revue

## Périmètre de la relecture

Le fichier `data/sources/annales/bts_cim_e51-bts-cim-juin-e51-corrige-2019_2019/sujet.txt` contient une **proposition de corrigé** de l’épreuve « Mini drone », de la page de garde à DC10/10. Les libellés des questions et le barème y figurent. La relecture porte sur cette proposition et sur les solutions rédigées à partir d’elle. Le répertoire source contient uniquement le texte et le PDF de cette proposition.

Les dessins ont été vérifiés dans le fichier `sujet.pdf` du même répertoire. Le dossier technique de la même session, code 19-CDE5PI-ME1, est disponible dans `data/sources/annales/bts_cim_e51-bts-cim-juin-e51-dt-2019_2019/`. Ses tableaux et ses planches complètent le texte sur les dimensions, les conditions de fabrication, les données de simulation et le choix des composants.

Les deux versions suivent les **19 questions** du barème DC10, avec une solution par repère.

| Repères | Contenu | Questions | Points proposés |
|---|---|---:|---:|
| 1.1 à 1.3 | Implantation et coût | 3 | 13 |
| 2.1 à 2.4 | Comparaison économique | 4 | 7 |
| 3.1 à 3.3 | Choix de la presse | 3 | 6 |
| 4.1 et 4.2 | Étude rhéologique | 2 | 3 |
| 5.1 à 5.4 | Logement, éjection et broche de forme | 4 | 25 |
| 6.1 | Choix du matériau | 1 | 2 |
| 7.1 et 7.2 | Cambrage | 2 | 4 |
| **Total** | | **19** | **60** |

## Écarts relevés et traitement

| Questions | Nature et portée | Vérification et correction apportée |
|---|---|---|
| 1.3 | Conversion d’unités omise, incidence importante sur la masse si l’on applique littéralement la ligne de DC2 | Les 6 600 mm³ d’alimentation représentent 6,60 cm³. À 1,05 g/cm³, la masse est de 6,93 g. La conversion est explicitée dans les deux solutions. |
| 1.3 | Incohérence arithmétique et arrondi précoce, incidence sur le coût unitaire | La ligne imprimée à 1,67 g donnerait 0,00334 € de matière. DC2 affiche 0,00332 €. Avec 1,66625 g, on obtient 0,0033325 €. La pose revient à 0,111111… € avant arrondi. Le coût recomposé est de 0,156943611… € alors que les montants affichés dans DC2 s’additionnent à 0,15582 €. |
| 2.1 à 2.4 | Propagation de l’écart précédent et arrondi du seuil, incidence limitée à la valeur numérique | La droite de DC3 est conservée pour reproduire le tracé demandé. Une autre colonne donne le contrôle avec les coûts sans arrondis intermédiaires. Les deux méthodes conduisent à la même décision. |
| 3.1 | Arrondi mineur de surface sur DC4 | Les 4 514 mm² donnent 45,14 cm². La pression de 1 000 bar produit 45 140 daN, soit 451,4 kN. Le tableau de DC4 arrondit la surface à 45 cm² et obtient 45 000 daN. |
| 3.2 et 3.3 | Divergence de capacité entre deux tableaux, sans effet sur le choix | Pour l’ARBURG 170S, DT4 donne 15 cm³ et DC4 indique 34 cm³. La comparaison emploie DT4 et signale les deux valeurs. Dans les deux cas, la grappe de 12,784 cm³ passe en volume. Le verrouillage de 150 kN reste insuffisant. Seule la DEMAG 500 convient. |
| 4.1 et 4.2 | Renvoi documentaire décalé, risque de lire les mauvais documents | DC5 renvoie à DT7, DT8 et DT9. Dans le dossier fourni, les cartes se trouvent en DT5, DT6 et DT7. DT8 et DT9 sont les extraits de catalogue des éjecteurs. |
| 6.1 | Généralisation à éviter | Le diagramme identifie une famille. Il faut encore retenir un état de l’acier inoxydable satisfaisant à la fois les 500 MPa de limite élastique et les 200 MPa de limite de fatigue. Aucune nuance précise n’est déduite du diagramme. |
| 7.1 et 7.2 | Même lettre pour deux angles, risque d’erreur de cotation | La table DT11 appelle β la correction de 3,5°. DC9 réutilise β sur la matrice pour 93,5°. Les deux corrigés réservent β à la correction et cotent directement 93,5° sur le dessin. |

## Contrôle de la décision économique

Les frais de montage, réglage, démontage et entretien sont répartis sur des lots de 8 000 supports conformément au modèle affine de DC3. La matière est calculée en retenant les 0,8 g par support de DT4. Pour dimensionner la presse, on utilise le volume géométrique de 773 mm³ de cette même colonne. La masse utile y est arrondie.

| Base | Intersection théorique | Premier multiple de huit rentable | Retour en mois | Gain après deux lots |
|---|---:|---:|---:|---:|
| Valeurs affichées de DC2 | 14 527,28 | 14 528 | 1,816 | 506,88 € |
| Données de DT4 sans arrondis intermédiaires | 14 574,86 | 14 576 | 1,822 | 488,90 € |

Le nombre 14 527 du graphique est la valeur arrondie de l’abscisse du croisement. L’ordonnée du croisement de DC3 est d’environ 7 263,64 €. Le repère de 6 558 € correspond à la nouvelle solution pour 10 000 pièces. **Le délai de six mois est respecté dans les deux calculs.**

## Dessins, lectures graphiques et limites

Les tracés et les coupes disparaissent en partie ou en totalité dans le texte extrait. Les schémas des deux versions sont des croquis de principe hors échelle. Les valeurs ci-dessous proviennent des cotes et des légendes lisibles dans les PDF du dépôt.

- **Q1.1 et Q1.2.** La vue DC1 confirme l’orientation des huit rectangles de 16 × 24 mm et la distance minimale de 11,50 mm entre coins voisins. Cette distance provient de la cote du dessin. Aucune dimension de carotte n’a été estimée sur l’image.
- **Q2.2.** Les points du graphe ont été recalculés avec les équations de coût. Les coordonnées et les échelles permettent de refaire le tracé malgré la résolution limitée du dessin en caractères.
- **Q4.1 et Q4.2.** Les échelles colorées varient entre simulations. Les maxima de gaine libre sont de 1,917 mm et 1,405 mm. DC5 attribue le point à la première position. Le texte ne précise pas de règle générale de classement pour ce critère. La position 2 est retenue pour ses pertes de charge et son temps avant éjection plus faibles.
- **Q5.1.** La coupe DC6 situe le jeu A de 0,30 mm sur un rayon. Le jeu diamétral de 0,60 mm conduit au lamage de 3,50 mm. La flèche du jeu maximal de 0,10 mm est lue sur un côté de la portée de 2,40 mm. Le diamètre de 2,60 mm en découle comme borne supérieure sous cette hypothèse. Le retrait axial assurant l’appui de la carte reste une condition de signe, faute de cote chiffrée.
- **Q5.2 et Q5.3.** Les références et longueurs de DC6 ont été confrontées aux lignes de diamètre 3,5 mm des catalogues DT8 et DT9. La coupe B-B et les détails C et D de DC7 permettent de situer les têtes et les guidages. DT8 indique que la batterie n’est pas dimensionnée. Aucune course ni longueur de recoupe n’est fixée.
- **Q5.4.** La solution S1 de DC8 suffit pour la demande d’une gamme. La longueur de 24,00 mm se déduit de DT10 en faisant affleurer l’insert à l’arrière. Les croquis indiquent les états avant et après usinage. Le diamètre et la position cotée de la goupille ne sont pas fournis. Le besoin de reprise dépend du rayon résiduel et des raccordements de 0,25 mm admis sur le dessin.
- **Q6.1 à Q7.2.** Les axes et domaines du diagramme DT12 ainsi que la ligne de correction du DT11 ont été relus sur les planches. L’égalité entre le rayon intérieur et l’épaisseur, tous deux de 0,20 mm, justifie le choix de la première ligne des aciers inoxydables. La cote est placée entre le plat et le flanc conformément à DC9.

Aucune question du barème n’est laissée sans réponse. Les limites restantes concernent la cotation de fabrication absente des planches et la représentation hors échelle des dessins.
