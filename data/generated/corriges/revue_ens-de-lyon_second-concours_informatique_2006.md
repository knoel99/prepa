# ENS de Lyon Second concours — Informatique 2006 · Revue

## Source et périmètre

Le fichier `sujet.txt` contient uniquement cinq caractères de saut de page. La relecture s’appuie sur les cinq pages du `sujet.pdf` présent dans le même répertoire, soit la couverture et les quatre pages de l’énoncé. Les formules, les quatorze questions et le tableau de transvasements de la page 3/4 ont pu être lus sur le scan. Le graphe demandé en Q9 a été reconstruit à partir de la règle de transvasement. La grille et le tableau des destinations donnent ensemble ses sommets et tous ses arcs.

## Points relevés

| Question | Nature et gravité | Traitement dans les deux corrigés |
| --- | --- | --- |
| Q1 | Lacune de la récurrence imprimée, majeure | La formule par la dernière route traite les trajets non vides. Une ville isolée donne un contre-exemple sur la diagonale si le trajet vide est compté. Le terme hérité de la couche précédente apporte ce cas et fournit une récurrence valable pour tous les couples. |
| Q4 et Q5 | Cas limite des probabilités nulles | La transformation logarithmique est appliquée aux routes de probabilité strictement positive. Si elles ne suffisent pas à relier les deux villes, le réseau complet distingue une destination inaccessible d’un itinéraire de fiabilité nulle. |
| Q6 | Convention de modélisation | La solution principale autorise la jonction aux étapes du graphe, avec une durée symétrique par section. La variante où les équipes peuvent se rejoindre en pleine section repose sur l’additivité des temps de construction des portions. |
| Q7 | Coquille de notation, mineure | La définition imprimée de $A(u,v,d)$ parle d’un itinéraire de $x$ à $y$. Les variables de la définition sont prises comme $u$ et $v$. Le parcours tient compte des routes de durée nulle et du cas $d=0$. |
| Q9 | Convention de comptage | Le transvasement valide est une opération orientée avec un volume strictement positif. Le graphe compte 58 arcs, dont 34 regroupés en 17 paires réciproques. Le comptage par paires de sommets reliés donne 41. |
| Q8 à Q14 | Hypothèse d’unité entière, majeure pour Q12 | Les capacités sont prises entières dans l’unité de mesure. Sans cette hypothèse, la division par deux des capacités de l’exemple conserve 16 états accessibles, alors que la borne demandée vaut 8. Pour $Y<X<Y+Z$, le décompte du bord tronqué donne la borne $X+Y+Z$. |

## Vérifications

- Les distances et itinéraires de Q3 ainsi que les durées exactes de Q7 ont été comparés à des calculs indépendants sur 160 petits réseaux orientés. Les cas incluent des routes de durée nulle, des villes inaccessibles et des trajets vides.
- Les critères de Q4 et Q5 et la jonction aux étapes de Q6 ont été vérifiés par énumération de chemins simples sur de petits graphes.
- Le graphe de l’exemple a été contrôlé arc par arc. Les deux trajets de Q10 sont simples et valides. Le parcours par niveaux donne sept transvasements au minimum. Le calcul pondéré donne un minimum de 22 pintes transvasées au total.
- Les deux énumérations des états et les deux algorithmes de partage ont été vérifiés sur 1 540 triplets de capacités entières positives. Les parcours incluent des cibles impossibles et des domaines tronqués.
- Les deux versions couvrent Q1 à Q14 dans l’ordre de l’énoncé. Le guidé donne deux indications avant chaque solution et sa longueur dépasse 1,2 fois celle du brut. Les blocs mathématiques et l’encodage ont été contrôlés localement.
