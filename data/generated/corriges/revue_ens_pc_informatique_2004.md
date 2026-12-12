# ENS PC — Informatique 2004 · Revue du corrigé

## Identification du sujet

Le [fichier demandé](../../../../sources/annales/ens_pc_informatique_2004/sujet.txt) a été lu en entier. Ses 814 octets forment une notice de provenance. Elle ne contient ni les questions ni les figures.

Le [registre des épreuves de 2004](../../../../../src/bellecopie/corpus/banques_donnees/ens_informatique_2004.py) associe la même adresse source et la même description à l’épreuve d’informatique MP-PC. La garde du [cahier commun numérisé](../../../../sources/annales/ens_mp-pc_informatique_2004/sujet.pdf) confirme le code ULC 414, la session 2004, la filière PC, groupe I, les ENS de Paris et Lyon et la durée de quatre heures. Ce cahier est distinct de l’épreuve de mathématiques-informatique.

Les six pages ont été lues, de la garde à l’annexe A. Les deux versions couvrent **Q1 à Q13**, y compris les cinq demandes de Q4, les quatre de Q5, les quatre de Q7 et les deux de Q13. La revue porte sur la rédaction issue de l’énoncé. Aucun avis n’est attribué au jury.

## Figures et données

- **Page 4, figure 1.** Les symboles et les flèches sont lisibles sur le scan. Les sommets ET sont 1, 4, 6 et 8. La diagonale de 8 vers 3 et les deux sens entre 6 et 9 ont été contrôlés. Le tableau de Q5 reproduit les types et les neuf listes de successeurs.
- **Page 4, figure 2.** La pile initiale, la mise à zéro du compteur de la cible et le test d’égalité à zéro après décrémentation ont été vérifiés sur le programme imprimé.
- **Page 5, Q8.** Les deux tables de destinations et de types ainsi que l’absence d’état final sont lisibles. Les calculs donnent les suffixes encore présents au moment où chaque branche s’arrête.

La limite de la notice textuelle est ainsi levée pour toutes les questions. Aucune donnée graphique n’a été estimée.

## Difficultés de l’énoncé et traitement retenu

| Repère | Gravité | Constat et réponse |
|---|---|---|
| Q1 | Majeure | La définition autorise un sommet OU sans successeur. En ce sommet la formule impose le singleton de départ. Les deux versions précisent la condition de validité de l’affirmation et donnent un contre-exemple. |
| Q2 | Majeure | Deux applications compatibles peuvent justifier une même cible par des successeurs différents. Un graphe de quatre sommets sans puits réfute la conclusion. Q3 établit directement l’existence du plus petit point fixe par itération croissante. |
| Q5.1 | Mineure | La notation imprimée pour la ligne initiale se lit comme le singleton du sommet. La récurrence emploie exclusivement le rang précédent. |
| Q7.2 | Majeure | La figure 2 oublie les sommets ET sans successeur autres que la cible. Le cas de deux sommets isolés réfute le résultat général. Empiler tous les compteurs initialement nuls corrige le défaut. La preuve sépare le compteur de la cible, forcé à zéro, de ceux auxquels s’applique l’invariant suggéré. |
| Q8 à Q13 | Mineure | La définition donne un type par couple état-lettre. La notation abrégée $\tau(q)$ des règles de calcul se lit donc $\tau(q,a)$. L’ensemble final $Q_f$, omis dans le tuple du calcul, intervient au suffixe vide. |

## Choix de résolution

Le sujet autorise le langage au choix. Les programmes Python utilisent les listes de successeurs sans répétition et les tableaux de booléens permis en page 3. Les sommets sont numérotés de 1 à $N$, les états du programme de Q11 à partir de 0. Les unions et intersections vides sont prises dans $V$.

- **Q5 à Q7.** Chaque colonne conserve une cible fixe. En Q6, réunir les résultats en fin de calcul évite de confondre « il existe une cible commune » et « chaque successeur a une cible ». En Q7, la correction de l’initialisation conserve la complexité linéaire.
- **Q9 à Q12.** Les transitions non déterministes lisent chacune une lettre. Le cas de plusieurs départs est traité, y compris pour le mot vide. En Q12, l’arc part de l’ensemble calculé pour le mot prolongé à gauche et aboutit à celui du suffixe. Le sous-ensemble vide peut lui-même être un état final.
- **Q13.** Les bits sont testés aux longueurs impaires, conformément à l’indication. L’état $H$ interdit une nouvelle acceptation après débordement. Chaque liste de destinations est exclusivement conjonctive ou disjonctive.

## Contrôles locaux

Les essais suivants ont été effectués en mémoire, à partir des programmes des deux versions ou, pour les constructions mathématiques, de leurs règles de transition.

| Périmètre | Vérification | Résultat |
|---|---|---|
| Q2 et Q4 | Test des deux applications du contre-exemple, puis de leur intersection | Les deux premières sont compatibles, l’intersection échoue en $r$. |
| Q5 | Recalcul ensembliste des 63 cases à partir des arêtes, puis passage au rang 7 | Le dernier ajout est 8 en ligne 4 au rang 6. Le rang 7 est identique. |
| Q4 à Q7 | Tous les 4 164 graphes orientés de un à trois sommets avec boucles possibles et tous les choix ET/OU. Comparaison à l’itération directe des équations de compatibilité | Accord sur tous les couples de sommets et les 33 032 couples graphe-ensemble cible. |
| Q8 | Vérification des six branches, des choix et des arrêts sur `true` à partir de la table du sujet | Les trois mots ont un calcul réussi. |
| Q10 à Q12 | 200 automates binaires de un à quatre états, chacun testé sur les 63 mots de longueur au plus 5 | Sur 12 600 cas, le test par suffixes et l’automate non déterministe concordent avec la récursion sur les arbres. Le dual donne toujours le résultat opposé. |
| Q13 | Évaluation des transitions pour chaque entier $n$ de 0 à 10, de la longueur 0 à la longueur $3\cdot 2^n+5$ incluse | Sur les 6 207 essais, la seule longueur acceptée pour chaque $n$ est $2^n$. Les bits et le test de débordement concordent avec le calcul binaire. |

Les deux corrigés ont chacun treize rubriques de solution dans l’ordre du sujet. Le guide place des indications avant chaque solution. Les formules ont été contrôlées avec la version locale de KaTeX.
