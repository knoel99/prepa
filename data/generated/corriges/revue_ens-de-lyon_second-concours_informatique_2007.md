# ENS de Lyon Second concours — Informatique 2007 · Revue

## Source et figures

Le fichier `sujet.txt` a été lu en entier. Il contient uniquement sept sauts de page. Les deux corrigés s’appuient sur la lecture des sept pages du `sujet.pdf` du même dossier. Les schémas et les encadrés nécessaires aux réponses sont lisibles dans le scan.

| Page | Données vérifiées sur le scan |
| --- | --- |
| 3 | L’arbre développé de QII-1 a cinq nœuds d’opération et une hauteur de trois. L’exemple de constructeur place les deux arbres sous le nœud portant l’opération. |
| 4 | Le GAD d’exemple partage l’entrée $x$ et le calcul de $x^2$. Le schéma demandé en QIII-1 est donné par niveaux, avec les deux opérandes de chaque produit. |
| 5–7 | Les programmes machine imprimés dans le sujet ont été relus ligne par ligne. Les arcs sont orientés du producteur vers le lecteur, avec les entrées distinguées des instructions. |

## Points d’interprétation

- **QIII-3.** La hauteur est minimisée dans le modèle algébrique à additions et multiplications du sujet, avec les coefficients génériques comme entrées. La récurrence explore les partitions du support et les facteurs communs qui sont des puissances de $x$. Le nombre d’opérations indiqué pour la construction inclut les puissances partagées réellement utilisées.
- **QVI-1 à QVI-2.** L’encadré du sujet indique `p` comme résultat du programme de degré 3. La dernière affectation porte sur `p03`, qui contient le résultat et termine les chaînes de dépendances.
- **QVI-4 à QVI-5.** QIII-3 impose un degré égal à une puissance de deux. QVI-5 renvoie à cette construction pour le degré 7. Le corrigé applique la même récurrence au support des exposants 0 à 7. Cette instanciation a une hauteur de cinq, mais demande six lignes sur le processeur à quatre unités.
- **QVI-6 à QVI-7.** Le générateur par blocs donne une borne supérieure constructive. La recherche sur les valeurs disponibles établit une procédure exacte de minimisation. La borne inférieure de travail permet de conclure sur l’utilisation asymptotique des deux variantes.

## Vérifications

Les 26 questions sont présentes dans chaque version. Les boucles et les arbres ont été testés localement. Les programmes machine des degrés 5 et 7 ainsi que le générateur par blocs jusqu’à $p=8$ ont été vérifiés sur des polynômes formels, avec contrôle des lectures et de la capacité de chaque ligne. Un contrôle exhaustif au degré 7 confirme l’impossibilité d’exécuter les circuits de hauteur cinq en cinq lignes de quatre instructions.

Le guidé contient environ 1,6 fois le nombre de mots du brut. Les en-têtes, les indications avant chaque solution, l’encodage et les délimiteurs ont été contrôlés. Les formules des deux versions ont été rendues localement avec KaTeX.
