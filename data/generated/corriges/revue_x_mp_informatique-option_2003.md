# X MP — Informatique (option) 2003 · Revue

## Source et couverture

Le fichier demandé, sujet.txt, a été lu intégralement. Il contient six sauts de page et aucun texte exploitable. La rédaction s'appuie sur la lecture des six pages du PDF présent dans le dépôt. La figure 1 permet de lire les deux arbres utilisés en Q1, Q6 et Q14, et les tableaux de l'énoncé sont lisibles dans le PDF. La figure 2 illustre la distinction entre sommets lourds et légers. Toutes les données graphiques nécessaires aux réponses ont pu être lues. [Sujet en texte](../../../../sources/annales/x_mp_informatique-option_2003/sujet.txt) · [Sujet en PDF](../../../../sources/annales/x_mp_informatique-option_2003/sujet.pdf)

Les deux versions répondent aux questions Q1 à Q17, y compris les deux sous-questions de Q17. L'épreuve propose des signatures en Caml et en Pascal. Les corrigés annoncent le choix d'OCaml et emploient sa notation moderne pour les tableaux. La revue porte sur cette rédaction à partir du sujet. Aucun rapport de jury n'est fourni avec ces fichiers.

## Points vérifiés et précisions

| Question | Point contrôlé | Traitement |
| --- | --- | --- |
| Q1, Q6 et Q14 | Résultats dépendant de la figure 1 et des tableaux de l'énoncé | Matrice des ancêtres communs recalculée à partir du tableau des pères, étiquettes binaires vérifiées par parcours infixe, valeurs de Q14 recalculées à partir des listes de fils réordonnées. |
| Q8 et Q9 | Taille des sous-arbres et repérage des multiples de puissances de deux | Les fils de Q8 existent si $h\ge 1$. En Q9, la preuve établit l'alignement des intervalles d'étiquettes avant de conclure à l'unicité. |
| Q10 | La borne écrite avec $\log_2(q-p)$ exige un traitement des petits écarts | L'algorithme teste le singleton, puis réduit l'intervalle des candidats pairs. Le temps est constant pour les écarts $0$ et $1$, et logarithmique pour les écarts plus grands. |
| Q12 | La racine est légère et son propre père par convention | L'inégalité de poids est démontrée pour tout sommet léger distinct de la racine. La borne stricte sur le nombre d'ancêtres légers vaut pour $n>1$. L'arbre réduit à sa racine donne l'égalité. |
| Q13 et Q15 | Cime d'un sommet léger et ordre de calcul des étiquettes | La cime d'un sommet léger est son père. Le parcours de Q13 transporte le plus proche ancêtre léger, éventuellement égal au sommet courant. En Q15, la cime d'un sommet non racine a déjà été visitée au moment de concaténer son étiquette. |
| Q14 | L'ordre relatif des fils légers est libre dans la définition d'un arbre gauche | Les corrigés appliquent la convention de Q11. On place le premier maximum en tête et on conserve l'ordre initial des autres fils. Dans cet exemple, le rang de $6$ et celui de $3$ changeraient si on les intervertissait. |
| Q17 | Le dernier bloc lourd commun peut être représenté par des couples différents | On compare les couples entiers et on traite le cas où deux suites lourdes partagent un début. La borne de a) compte les entiers de l'étiquette. |

## Contrôles locaux

- Le contrôle de forme a confirmé l'ordre des dix-sept questions, les dix-sept solutions, les indications placées avant chaque solution du guide et les paires de délimiteurs des formules. Le guide représente environ 1,96 fois la longueur du brut en mots.
- La récurrence de Q10 a été vérifiée sur les 45 150 intervalles d'entiers positifs aux bornes comprises entre $1$ et $300$, par comparaison directe des plus grands diviseurs qui sont des puissances de deux.
- Le décodage, la longueur des étiquettes et la réponse de Q17b ont été vérifiés sur 5 914 arbres de taille au plus $8$ où les pères sont numérotés avant leurs fils. Les résultats de Q17b concordent avec le calcul direct par les pères sur les 362 879 couples ordonnés de sommets de ces arbres.
- Les contrôles algorithmiques ont été effectués sur des transcriptions de référence en Python. Aucun compilateur OCaml n'était disponible pour exécuter les blocs du corrigé.
