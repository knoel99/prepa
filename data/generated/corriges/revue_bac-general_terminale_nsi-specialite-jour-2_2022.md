# Bac général Terminale — NSI (spécialité) — jour 2 2022 · Revue du corrigé

## Périmètre

Relecture des deux versions rédigées à partir du sujet **22-NSIJ2ME1**. Les 14 pages de l’extraction texte ont été lues en entier. La vérification couvre les 21 questions numérotées et leurs sous-questions, soit 47 réponses sur les cinq exercices. L’épreuve demande au candidat d’en choisir trois.

## Limites de l’extraction texte

Les éléments suivants sont illisibles ou absents dans `sujet.txt`. Ils ont été relevés dans le `sujet.pdf` du même dossier.

| Repère | Limite du texte seul | Donnée vérifiée dans le PDF |
| --- | --- | --- |
| Exercice 1, Q1, Q2a et Q3a, p. 2 | Les deux dessins d’arbres ont disparu. On peut expliquer comment lire un arbre ou compter les appels, mais les valeurs et les positions des nœuds dépendent des figures. | La figure 1 contient huit nœuds et l’arbre de Q2a a pour racine 15, avec les feuilles 13 et 21. |
| Exercice 2, Q1, p. 4–5 | Le dessin d’exemple et les valeurs des piles à réduire manquent. La règle des parcours reste lisible. | Les quatre piles demandées ont été transcrites du sommet vers la base. Leur simulation donne notamment B comme seule pile gagnante en Q1b. |
| Exercice 3, Q1d, Q2a, Q3 et Q4b–d, p. 7 et 9 | Le schéma du réseau et le dessin à compléter sont absents. Les tables RIP donnent certains prochains sauts, avec une information partielle sur la topologie. | Les rattachements des réseaux locaux et les huit liaisons entre routeurs ont été relevés sur la figure 1. Ils permettent d’énumérer les routes et de pondérer le graphe. L’adresse proposée en Q1d suppose qu’elle est libre. |
| Exercice 3, Q4a–d, p. 8–9 | La fraction du coût OSPF manque et les exposants des débits sont aplatis. | La formule du sujet est $c(d)=10^8/d$. Les débits sont $10^7$, $10^8$ et $10^9$ bit/s. Les coûts 10, 1 et 0,1 suivent de ces données. |
| Exercice 5, p. 12–14 | Les dessins de la grille, du voisin ouest et des bandes du cas de base sont absents. | Les conventions de coordonnées se lisent aussi dans le texte et par la condition du cas nord. Le labyrinthe de Q6 est construit à partir des règles de coupe et d’ouverture écrites dans l’énoncé. |

Les deux fichiers consultés sont conservés ensemble dans le dépôt. [Extraction texte](../../../../sources/annales/bac-general_terminale_nsi-specialite-jour-2_2022/sujet.txt) et [PDF du sujet](../../../../sources/annales/bac-general_terminale_nsi-specialite-jour-2_2022/sujet.pdf).

## Points vérifiés et corrections apportées

| Repère | Point de vigilance | Traitement retenu |
| --- | --- | --- |
| Exercice 1, Q3a–b | Les appels sur `None` font partie du comptage. La comparaison est large pour compter une valeur égale au seuil. | Le comptage initial donne 17 appels, dont l’appel de départ et les neuf appels sur un arbre vide. Le code optimisé conserve le cas d’égalité et saute le sous-arbre gauche lorsque sa visite est inutile. |
| Exercice 2, Q4 | Comparer les tailles de `p` et de `q` après le parcours serait toujours vrai, car le parcours modifie puis renvoie la même pile. | La taille initiale est mémorisée avant l’appel. Sa diminution justifie la poursuite et la terminaison de la récursion. |
| Exercice 3, Q3c–d | Après coupure, C peut joindre D en deux sauts par E ou par F. Le critère RIP donne une égalité. | La table proposée conserve E, le choix initial. Les deux parcours minimaux depuis B sont donnés. |
| Exercice 4, Q1 et Q3 | Les résultats de Q1 s’appuient sur les données initiales. La modification d’« Imagine » intervient ensuite. | L’année apparaît comme 1970 dans le résultat du tri, puis passe à 1971 dans la requête `UPDATE`. La condition cible la clé primaire du morceau. |
| Exercice 5, Q5, ligne 27 | Incohérence de sens dans le squelette. L’appel donné place la seconde cellule à l’est de la première alors que les branches fournies et complétées traitent le Nord et l’Ouest. Sur une bande horizontale, cet appel laisserait les murs intérieurs en place. | Les arguments représentant les deux cellules sont inversés à la ligne 27 pour déclencher la branche ouest. La branche verticale ordonne les cellules pour déclencher la branche nord. Les deux boucles partent des coordonnées de la sous-grille. |

## Contrôles locaux

- Les parcours RIP et OSPF ont été comparés à l’énumération des chemins simples du graphe initial ou du graphe après coupure, selon la question. Les six chemins de A à D et les sept chemins pondérés de B à D ont été retrouvés.
- Les extraits Python ont été vérifiés en mémoire. Les essais couvrent le comptage dans l’arbre, les quatre piles du sujet, des piles courtes supplémentaires et les cas de base sur des bandes décalées de l’origine. Le dessin du labyrinthe correspond aux 31 passages calculés.
- Les requêtes SQL ont été vérifiées sur les deux tables du sujet dans une base SQLite en mémoire, avec les contraintes de clés actives.
- Les titres, les repères, les indications et les blocs mathématiques ont été contrôlés dans les deux fichiers. Le guidé dépasse le seuil de longueur demandé.
