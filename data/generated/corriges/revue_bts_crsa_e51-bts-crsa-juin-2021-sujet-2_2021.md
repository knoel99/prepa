# Revue — BTS CRSA — e51 bts crsa juin — 2021 sujet 2 2021

## Périmètre

Les deux versions traitent les 18 questions de l'épreuve E51, code 2106-CSE5CCF. L'extraction `sujet.txt` a été lue intégralement. Les figures, tableaux de catalogue et documents réponses dont l'extraction omet le contenu ont été examinés dans le `sujet.pdf` de la même annale. La vérification s'appuie sur l'énoncé et ses annexes.

## Lectures graphiques et limites

| Questions | Élément manquant ou incomplet dans le texte | Lecture, résultat et limite |
|---|---|---|
| Q2 | Profil de vitesse et fiche UR5e | La rampe de la page 7 dure 0,4 s. Les 50 mm/s de la ressource 1, page 12, sont inscrits sous l'en-tête « Tolérance ». Leur emploi comme vitesse limite de calcul conduit à 125 mm/s², cohérent avec les 130 mm/s² imposés ensuite. La consigne effective du robot reste indéterminée. |
| Q3–Q5 | Trajet du robot, tableaux de ventouses et propriétés du grand couvercle | Les figures des pages 6 et 13 confirment les translations verticale et horizontale avec prise à plat. La ressource 3, page 14, donne 1,20 N en diamètre 14 mm et 2,30 N en diamètre 16 mm. La masse de 624,61 g est lisible sur la fiche illustrée de la page 7. |
| Q6–Q8 | Orientation des caisses et caractéristiques chiffrées du convoyeur | Le schéma de la page 3 oriente la longueur extérieure dans le sens du déplacement. La ressource 4, page 15, donne la capacité maximale de 50 kg/m et une plage de 0,1 à 0,8 m/s sur la ligne de charge la plus élevée. |
| Q9–Q10 | Schéma du dépileur et mise en page des torseurs | Les pages 9 et 10 donnent le sens de poussée et les normales aux contacts A et B. L'intitulé du torseur en B identifie l'action des boîtes supérieures, malgré la répétition de l'indice du bâti dans sa notation. |
| Q12–Q13 | Plan non coté du dépileur et tableaux du vérin | Les cotes de course et de hauteur sont estimées à partir de la ressource 5. Les tableaux des ressources 6 à 8 permettent de désigner un candidat au diamètre et à la course, avec une réserve sur sa hauteur de montage. Le recoupement du plan est détaillé ci-dessous. |
| Q14 | Vues du document réponses 1 | Le PDF page 25 donne les positions du magasin et de la boîte dépilée. Le tiroir proposé est décrit par ses surfaces et ses positions, avec un jeu de passage et un appui continu pour la pile. La vue d'origine est dépourvue de cotes fonctionnelles du tiroir. |
| Q15–Q17 | Débits, références et nomenclatures | Les ressources 9 à 11, pages 21 à 23, permettent de lire les capacités d'aspiration de 16 et 36 L/min, les références des éjecteurs et la désignation du 5/2 Festo. Le code de connexion C1 correspond à la forme C du catalogue. |
| Q18 | Symboles et schéma du document réponses 2 | Les pages 24 et 26 permettent de décrire le raccordement de chaque port et l'orientation des régleurs. Les trois groupes de ventouses sont dimensionnés en Q16. Leur numérotation est un choix de câblage qui suppose un positionnement centré du format B et de l'échantillon. |

## Recoupement des cotes du dépileur

À la taille native du PDF, la vue de côté de la ressource 5 (page 16) donne environ 15,5 mm entre la surface d'appui du vérin rentré et la face droite de la boîte dépilée. La hauteur du segment d'appui au-dessus du socle est proche de 5,9 mm. À l'échelle imprimée de 1:8, cela donne environ 124 mm de course et 47 mm de hauteur. La lecture suppose que la face de poussée se déplace directement entre les deux plans repérés.

Sur le document réponses 1 (page 25), les mêmes mesures donnent environ 18,8 mm et 6,9 mm. Avec l'échelle imprimée de 1:5, on obtient environ 94 mm et 35 mm. L'écart entre les deux résultats dépasse la précision de lecture du trait. La Q12 retient la ressource 5, explicitement visée par la consigne.

Le tableau de la ressource 6 indique une course de 125 mm à partir du diamètre de 32 mm, d'où le candidat `DFM-32-125-P-A-GF`. La documentation dimensionnelle jointe s'arrête au diamètre de 16 mm, ce qui laisse la hauteur du modèle de 32 mm indéterminée. Si les mesures du document réponses 1 étaient celles du montage, le `DFM-12-100-P-A-GF` satisferait les seuils de diamètre et de course, ainsi que la hauteur si sa cote `H1` de 28 mm est orientée verticalement. La désignation définitive dépend de la cote réelle de montage et du plan dimensionnel du vérin correspondant.

## Contrôles de cohérence

- Les masses de Q1 proviennent des dimensions nominales. La prise unitaire de Q3 utilise les 70 g prescrits pour la suite. Le facteur de sécurité intervient une seule fois, dans les forces théoriques.
- Pour le convoyeur, le transfert correspond à la longueur d'une zone. La masse linéaire se calcule sur la longueur de la caisse. Le format B dimensionne la charge linéaire.
- Les 10 N de Q10 correspondent au seuil de glissement. Le diamètre de Q11 est calculé avec les 20 N retenus par le sujet, sur la section pleine du piston.
- La minimalité de trois éjecteurs suit des limites de débit et de la nécessité d'isoler la ventouse d'échantillonnage. Le schéma de Q18 règle les deux vitesses à l'échappement et alimente la chambre côté tige dans la case du ressort, sous alimentation générale.
