# BTS STI — sous e51 notice de calculs sujet 2 — u51 2015 sujet 2015 · Revue

## Périmètre de la relecture

Les deux versions sont des rédactions originales à partir du sujet AFE5NC du BTS Aménagement finition, session 2015. La relecture porte sur les questions 1 à 15, y compris les tracés du DR1 et le tableau du DR2. Aucune copie candidate ni aucun rapport de jury n’accompagnent le sujet dans le dossier consulté.

Le texte intégral a été confronté aux 17 pages du PDF du même dossier. Le dossier travail passe du titre 3 au titre 5. Le titre 4 est repris du plan de travail, page 11 du PDF. Les Q10 à Q12 y sont regroupées, car le calcul de section prépare la vérification en flexion. La numérotation des questions reste inchangée.

## Limites de l’extraction et lectures vérifiées

Plusieurs planches se réduisent à leur titre dans le fichier texte. Les données suivantes proviennent des figures lisibles du PDF local.

| Questions | Source, page du PDF | Données retrouvées |
|---|---|---|
| Q1 à Q3 | DT1.A et DT2, p. 3 et 5 | Le panneau de 30 mm relève de la colonne 22 à 30 mm. La masse volumique moyenne est de 710 kg/m³. Le volume de 0,12 m³ est celui du MDF. |
| Q4 | DT1.B et dossier travail, p. 4 et 12 | Deux fixations hautes, contact inférieur O, bras de levier de 0,20 m et 0,70 m. |
| Q5 | DT3.A et DT3.B, p. 6 et 7 | Domaine d’emploi, plage de serrage, dimensions de la pièce fixée, valeurs de rupture et note sur les essais en BA13. |
| Q6 à Q9 | DT4 et DR1, p. 8 et 16 | De A vers B, les intervalles mesurent 0,80 m, 0,70 m et 1,00 m. C et D sont les noms donnés dans les corrigés aux points d’application intermédiaires. |
| Q10 à Q12 | DT5, rappel de Q11 et DR2, p. 9, 13 et 17 | Épaisseur 0,59 mm, hauteur de coupe 46,5 mm, largeur 36 mm, retours de 6 mm. O est au milieu de la face extérieure de l’âme. |
| Q13 à Q15 | DT4 et DT6, p. 8 et 10 | La position de la croix dans la partie basse permet de rapporter la cote de 0,848 m à B. La flèche maximale de 6,37 mm est inscrite sous la courbe. |

Les schémas de forces et les diagrammes sont restitués en texte avec leurs coordonnées et leurs valeurs numériques. Les ordonnées à reporter priment sur l’échelle des caractères. La déformée du DT6 est interprétée à partir de ses annotations, sans mesurer l’amplitude sur le dessin.

## Écarts et décisions de calcul

| Questions | Importance | Constat et traitement |
|---|---|---|
| Q3, Q4 et Q6 | Majeure | Le calcul des poids donne 1 956 N. Le schéma de Q4 impose 1 920 N, soit 36 N de moins. En Q4, le poids du schéma conduit à 27,4 daN par fixation. Les 1 956 N conduisent à 27,9 daN au dixième, valeur explicitement imposée pour le montant à partir de Q6. |
| Q5 | Majeure | Les 35 et 65 daN sont des moyennes de rupture en traction axiale avec ruine de la plaque. La HM 5 est une proposition parmi les modèles du tableau. La référence HM 5 × 37 S suppose une épaisseur serrée de 6 à 15 mm et une patte de 19 mm au plus. Ces épaisseurs, la résistance admissible sur le support réel et la tenue sous charge combinée restent à établir. |
| Q6 et Q7 | Modélisation | Comme sur le DT6, l’étude porte sur les deux efforts transversaux. Le cisaillement vertical du caisson est négligé par consigne. Le poids propre axial du profilé est omis dans ce modèle. Sa prise en compte ajouterait seulement au pivot une réaction verticale de 1,425 daN, d’après les 0,57 kg/m du DT5, sans modifier les diagrammes au premier ordre. |
| Q10 et Q11 | Majeure | Le calcul géométrique sans double compte des angles donne 29 519,49 mm⁴. La Q11 fixe 25 520 mm⁴. L’écart dépasse un arrondi et le dossier n’en précise pas l’origine. La valeur prescrite est utilisée en Q11 et Q12. |
| Q13 à Q15 | Lecture et hypothèse | Le DT6 fournit la flèche du montant simple. La valeur de 3,19 mm évoquée dans le guide est une estimation pour deux profilés identiques se partageant également la charge. Aucun essai du montage doublé ne figure au dossier. |

## Contrôles indépendants

**Équilibre et diagrammes.** Avec les axes du DR1, le couple appliqué au montant vaut −19,53 daN·m et celui des réactions +19,53 daN·m. Les aires des trois paliers de tranchant valent respectivement +6,2496, −14,0616 et +7,812 daN·m. Leur somme nulle restitue le moment nul en B. L’extrême en valeur absolue est en D. Le facteur 1,35 s’applique une seule fois.

**Section.** On peut contrôler les cinq rectangles du DR2 par soustraction. Au rectangle extérieur de largeur $b$ et de hauteur $h$, on retire le vide central puis l’ouverture entre les retours de cote extérieure $c$. Les trois rectangles ont le même axe horizontal de symétrie. Avec l’épaisseur $t$, on obtient

$$I_{Gz}=\frac{bh^3-(b-2t)(h-2t)^3-t(h-2c)^3}{12}$$

$$I_{Gz}\simeq29\,519{,}49\,\mathrm{mm^4}$$

Cette seconde décomposition confirme aussi l’aire de 75,6026 mm² et la position du centre à 13,23 mm de la face extérieure de l’âme. Les rayons de pliage ne sont pas cotés. Le calcul des deux versions repose sur les angles vifs dessinés.

**Vérifications finales.** Le moment majoré de 105 462 N·mm et la demi-hauteur de 23,25 mm donnent 96,08 MPa en module avec l’inertie imposée, soit environ 41 % des 235 MPa admissibles. La flèche de 6,37 mm représente 76,44 % de la limite calculée sur 2,50 m. Les deux critères sont satisfaits pour le montant. La validation complète des fixations reste hors de portée des seules données d’essai du DT3.B.
