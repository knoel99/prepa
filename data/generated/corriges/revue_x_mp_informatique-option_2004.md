# X MP — Informatique (option) 2004 · Revue

## Périmètre

Relecture des deux corrigés originaux sur les 17 questions du sujet local « Médians et Convexité ». Le fichier `sujet.txt` a été lu intégralement. Le PDF local a servi à vérifier les récurrences des pages 2 et 3 et les figures des pages 4 et 5. La revue porte sur la transcription, les preuves et le code des deux versions.

## Écarts et choix de correction

| Questions | Constat | Traitement |
| --- | --- | --- |
| Q6 et Q9 | L'extraction texte altère les symboles des constantes et des planchers. La page 3 place le facteur $7$ et le terme $+4$ hors du plancher. | Rétablissement des notations $\ell$, $\ell'$ et du second argument $7\lfloor n/10\rfloor+4$ d'après le PDF. |
| Q7 à Q9 | La condition textuelle $0\le 5i<n$ peut désigner un dernier groupe incomplet. Par ailleurs le décompte des groupes complets peut laisser jusqu'à $7\lfloor n/10\rfloor+6$ éléments dans la partie retenue. Pour $n=19$, une partie stricte de taille $13$ est possible alors que la borne imprimée vaut $11$. | Les indices de groupe satisfont $5i+5\le n$. Le reste est conservé pour la partition de $X$. Au besoin, Q8 extrait au plus deux minima de la partie retenue, ajuste le rang et respecte ainsi exactement le terme de Q9. |
| Q10 | La formulation suggère un changement d'ordre pour le coût réel. La récurrence construit une majoration en $O(n\log n)$ et ne fournit pas de minoration de cet ordre pour l'algorithme. | Le corrigé établit l'ordre du majorant et précise la portée de la comparaison. |
| Q11 à Q14 | Les flèches, traits et secteurs des figures sont absents ou disloqués dans le texte. Le sens du premier rayon est décisif pour les signes, et le dessin de l'arbre précise la numérotation des secteurs. | Lecture du PDF local. Le premier rayon prolonge $Q_1Q_2$ au-delà de $Q_2$ et se parcourt en direction de $Q_2$. Le code et les explications reprennent ce parcours, avec les sommets rangés dans le sens antihoraire. |
| Q12 à Q17 | Le sujet évoque des régions disjointes sans préciser la convention pour leurs traits frontières ni pour le bord du polygone. | Les tests utilisent les régions fermées. En cas d'égalité, le parcours donne priorité au fils gauche. Dans une feuille, le test porte sur le segment borné du polygone. Si une tangente porte un côté entier, le sommet rendu est une de ses extrémités. |

## Vérifications et limites

- Le raisonnement géométrique concerne un polygone d'aire positive dont les sommets sont ses coins. Une représentation contenant des points intermédiaires sur un même côté peut être ramenée à ces sommets avant la construction. Le code compte les opérations à coût constant et suppose que les déterminants et leurs intermédiaires tiennent dans le type `int`.
- La logique des algorithmes a été vérifiée par simulation locale en Python. Pour la sélection, tous les rangs ont été comparés au tri sur toutes les permutations jusqu'à sept éléments, complétés par des cas plus grands et des cas qui déclenchent les extractions. Pour la géométrie, 338 886 requêtes ont été comparées aux tests directs des demi-plans, dont des points du bord et des prolongements. Les contacts calculés ont été vérifiés sur tous les sommets. Les blocs OCaml n'ont pas été compilés.
- Les deux versions contiennent chacune 17 sections de solution. Les indications précèdent chaque solution du guidé. Les délimiteurs mathématiques et les caractères de contrôle ont été vérifiés, ainsi que la longueur du guidé.
