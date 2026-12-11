# Revue du corrigé — Bac général Terminale — NSI (spécialité) — jour 2 2026

## Périmètre

Relecture du brut et du guidé à partir des 16 pages de `sujet.txt`, lues intégralement. Les figures ont été vérifiées dans le fichier `sujet.pdf` du même répertoire d’annales. Les deux fichiers portent le code d’épreuve 26-NSIJ2ME1. La numérotation reprend les 11, 12 et 14 questions des trois exercices.

## Limites de l’extraction textuelle

L’extraction conserve le texte des questions, les légendes et les tableaux, tandis que les cinq illustrations se lisent dans le PDF local.

| Figure | Ce que permet la source textuelle | Vérification dans le PDF local |
| --- | --- | --- |
| Schéma réseau, p. 2 | Le tableau des six liaisons en p. 4 suffit pour établir la table RIP, recalculer la route après la panne de R3 et comparer les coûts OSPF. La Q5 donne les routeurs des deux sites concernés. | La figure confirme les liaisons et précise le passage du paquet par les commutateurs A et B dans le trajet de poste à poste. |
| Exercice 2, figure 1, p. 6 | Le texte situe la case vide de la grille mélangée en première ligne, deuxième colonne. La valeur demandée en Q1 reste indéterminée à partir de cette information. | La troisième ligne de la grille de droite est `[2, 10, 9, 4]`. La case de colonne d’indice 1 contient `10`. |
| Exercice 2, figure 2, p. 10 | Le texte définit les déplacements autorisés et donne l’exemple de l’indice 8 dans la grille à trois colonnes. Les voisins de l’indice 9 en Q11 se calculent par les écarts verticaux et horizontaux sur quatre colonnes. | Le dessin confirme l’indexation des cases et les voisinages orthogonaux utilisés dans l’exemple. |
| Exercice 3, figure 1, p. 11 | Les extraits donnent les attributs des trois tables et des valeurs qui permettent de suivre les identifiants. | Le schéma confirme les références `inscription.trajet` vers `trajet.id_trajet`, `inscription.passager` et `trajet.conducteur` vers `utilisateur.id_utilisateur`. |
| Exercice 3, figure 2, p. 14 | Le texte nomme les sept sommets et fournit le parcours. Les voisinages, l’ordre d’insertion en Q11 et les distances de Q14 dépendent des arêtes dessinées. | Les huit arêtes ont été relevées dans la figure. La liste d’adjacence symétrique a servi à vérifier l’ordre d’insertion et les trois lignes du tableau de distances. |

## Anomalie et choix de correction

- **Exercice 2, Q12 — anomalie d’initialisation.** La ligne 4 imprimée produit les valeurs de `0` à `n * n - 1`. La case vide doit être codée par `n * n` dès le départ. Les deux versions complètent les lignes 7 à 10 et corrigent aussi la ligne 4 avec `range(1, n * n + 1)`. Cette correction est nécessaire même avec zéro déplacement.
- **Exercice 2, Q6 — convention de comptage.** La définition porte sur toute la liste aplatie. En comptant les inversions qui impliquent aussi `16`, on obtient trois inversions et une distance de deux, soit une somme impaire.
- **Exercice 3, Q4 — date des trajets.** `heure` stocke la date et l’heure de départ, tandis que `arrivee` stocke la ville. La requête applique le filtre du 19 juin au départ. Sa borne basse inclut un départ à minuit et sa borne haute exclut minuit le lendemain.
- **Exercice 3, Q14 — indicateur.** Le point choisi minimise le trajet du covoitureur le plus éloigné. Les distances maximales vers P1, P2 et P3 valent respectivement 4, 2 et 3 arêtes. Elles coïncident ici avec les excentricités, car les distances entre points candidats valent deux arêtes.

## Contrôles effectués

- Recalcul de l’adressage IPv4, des sauts RIP et des coûts sur les chemins sans boucle de R1 à R4.
- Exécution des extraits Python des deux versions, avec vérification du refus d’un ajout à capacité atteinte, de l’affichage des routes, de la reconstruction des grilles et des tests de parité. Le critère de résolubilité a été confronté aux 24 permutations du taquin de côté deux. Le parcours en largeur du sujet a été rejoué sur le dictionnaire relevé dans la figure 2 du covoiturage.
- Exécution des requêtes SQL dans une base SQLite en mémoire alimentée par les tableaux du sujet. Les contrôles couvrent le comptage, l’ordre des trajets vers Nancy, les bornes à minuit, l’insertion, la modification, les jointures et le refus de supprimer le trajet 1296 encore référencé par une inscription.
- Vérification des en-têtes, de l’ordre des 37 questions et des blocs `Solution`, des indications dans le guidé, des formules et de l’encodage UTF-8. Le guidé mesure environ 2,2 fois la longueur du brut en caractères.
