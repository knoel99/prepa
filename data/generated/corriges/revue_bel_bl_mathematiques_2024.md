# Revue — BEL BL Mathématiques 2024

## Source et couverture

Le fichier `sujet.txt` a été lu intégralement. Ses six octets correspondent à des sauts de page. La rédaction s’appuie donc sur la lecture locale du PDF `data/sources/annales/bel_bl_mathematiques_2024/sujet.pdf`, couverture et cinq pages numérotées comprises. La lecture du scan a permis de retrouver toutes les données et les formules.

Le tracé demandé en (8c) est construit à partir du minimum de la droite et de l’exponentielle. Le croquis indique leur raccord en $(2,1)$ et la solution précise les deux abscisses où $f$ vaut $1/2$. En Q11, les intervalles et les hauteurs de la densité en escalier sont donnés explicitement.

| Problème | Questions | Items traités dans chaque version |
| --- | --- | --- |
| A | Q1 à Q11 | 24 |
| B | Q12 à Q17 | 22 |
| C | Q18 à Q24 | 23 |
| **Total** | **24 questions numérotées** | **69 items** |

Les lettres de l’énoncé sont conservées sous le numéro de la question principale.

## Vérification mathématique

- **Probabilités discrètes, Q1 à Q7.** L’énumération exacte porte sur les faces des dés, en comptant les répétitions de numéros. On retrouve $2/9$ pour une répétition et $1/18$ pour deux répétitions consécutives. Le temps $Z$ a une masse de $1/6$ au rang 2, différente des $14/81$ imposés par une loi géométrique de paramètre $2/9$. La finitude presque sûre est justifiée par les couples de lancers disjoints.
- **Densités, Q8 à Q11.** Les deux intégrales de normalisation valent chacune 1 avant multiplication par $\lambda$. L’espérance $13/6$ se retrouve en intégrant la probabilité de queue. Les seuils $a=\sqrt{8/3}$ et $b=2$ donnent bien les trois masses du dé vert. Les marches de Q11 ont une aire totale de 1 et reproduisent les masses du dé rouge.
- **Analyse, Q12 à Q17.** La positivité en (13e) assure que la récurrence reste définie. En Q15, la majoration télescopique contrôle à la fois les accroissements après le rang choisi et l’écart initial fixe. L’exposant $1/\alpha$ dans (15e) est celui qui donne la limite demandée en (15f). Le seuil de Q17 se vérifie aussi en écrivant $y=e^t/t$, dont le minimum sur $]0,+\infty[$ est $e$, atteint en $1$.
- **Algèbre, Q18 à Q24.** Les calculs de changement de base ont été vérifiés en arithmétique exacte en utilisant $v_3/\sqrt 3$ pour le contrôle des coordonnées. Le signe de l’angle correspond à la position du sinus dans (19g). Le vecteur du noyau de (20d) a été vérifié par multiplication, avec traitement séparé du cas où la matrice est nulle. Les identités de Q22 et Q23 ont été relues par produit matriciel, et le bloc de Q24 a été vérifié à partir de l’orthonormalité de ses colonnes.

Aucune erreur mathématique n’a été relevée dans les deux versions finales. Les 69 items disposent chacun d’une réponse.

## Contrôle de forme

- Les titres, l’avertissement et la signature demandés figurent dans les deux versions. Chacune comporte une présentation, un bilan et 24 sections de solution. Le guide contient 43 indications placées avant les solutions ainsi que des rappels de cours.
- Le brut compte 21 575 octets et le guidé 38 503 octets. Le rapport vaut 1,78 en octets et 1,77 en caractères.
- Les contrôles de structure et de densité du dépôt sur les deux corrigés ont été exécutés sans alerte. Les formules ont été converties localement en MathML sans erreur. Les délimiteurs des blocs sont appariés, les matrices utilisent `pmatrix` et chaque ligne de bloc comporte au plus une relation principale. L’encodage UTF-8 est contrôlé, ainsi que l’absence de caractères de contrôle hors fins de ligne.
