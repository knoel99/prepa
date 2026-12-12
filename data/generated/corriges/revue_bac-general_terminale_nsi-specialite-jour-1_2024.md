# Revue — Bac général Terminale — NSI (spécialité) — jour 1 2024

## Source et couverture

Les 15 pages de `sujet.txt` ont été lues et les figures ont été vérifiées dans le `sujet.pdf` du même dossier. Les deux documents portent le code 24-NSIJ1ME1. Les deux corrigés couvrent les 35 questions dans l’ordre du sujet, avec 11 questions à l’exercice 1, 10 à l’exercice 2 et 14 à l’exercice 3.

## Limites de l’extraction texte

| Passage | Information absente du texte | Élément utilisé dans le corrigé |
| --- | --- | --- |
| Exercice 1, pages 2 et 3 | Dessin des liens entre les cinq sites. | Les listes de successeurs de la page 3 suffisent pour déduire les prédécesseurs, les poids et le parcours. |
| Exercice 2, Q2 et Q3, page 7 | Topologie, raccordement des bureaux et coût de chaque liaison. | Lecture du dessin dans le PDF local. Le texte seul permet d’expliquer les critères de RIP et d’OSPF. |
| Exercice 2, Q4 à Q10, page 6 | Schéma relationnel, types, clés primaires et références des clés étrangères. | Lecture des quatre relations et des références dans le PDF local. |
| Exercice 3, Q8, page 12 | Dessin des deux premiers nœuds de l’ABR. | Les temps et l’ordre d’insertion donnés dans le texte déterminent l’arbre. Le PDF confirme que `eq2` est le fils gauche d’`eq1`. |
| Exercice 3, Q13, page 14 | Structure de l’ABR du classement général. | Le texte donne la règle de suppression. Le PDF permet de retrouver les fils de `eq2` et `eq5`, puis de déduire l’arbre final. |

## Écarts dans l’énoncé et choix de correction

- **Exercice 1, Q2 et Q10.** Le dessin indique 2 pour l’arc de `site1` vers `site5`, alors que le code de la page 3 lui donne 3. Les réponses suivent le code à compléter. Les scores de `s3` et `s5` valent alors tous deux 12 et le test strict de la fonction conserve `s3`.
- **Exercice 1, Q8 et Q10.** Chaque résultat part des couleurs initiales. Une exécution successive sur les mêmes objets requiert une remise à blanc, car le premier parcours les a marqués.
- **Exercice 2, schéma et Q7 à Q10.** Le texte annonce trois relations et le schéma en affiche quatre, dont `villes`. La requête de Q7 écrit `SELECT id` alors que la clé est `clients.id_client`. Le schéma marque aussi `reservations.nom_croisiere` comme `INT`, bien que la référence cible `croisieres.nom`, de type `TEXT`. Les requêtes utilisent le nom textuel conformément à la référence. Dans un SGBD à typage strict, la colonne de référence doit être déclarée avec un type compatible.
- **Exercice 2, Q6.** Le nom `Puerto sebo` de la réponse proposée diffère de `Puerto saibo` dans la liste des villes autorisées. La requête utilise l’orthographe demandée et des apostrophes SQL droites. Les coordonnées des quatre villes ne figurent pas dans l’énoncé. La solution indique de renseigner leurs données réelles si des lignes manquent dans `villes`.
- **Exercice 3, Q10 et Q11.** Le commentaire précédant `construction_arbre` annonce une liste de `Noeud`. Le code appelle `Noeud(liste[0])` puis transmet chaque autre élément comme argument `eq` à `inserer`. Les éléments attendus par ce code sont donc des objets `Equipe`.
- **Exercice 3, Q13 et Q14.** Les temps cumulés ne figurent pas dans l’énoncé. La suppression utilise la structure du classement général et le minimum du sous-arbre droit comme successeur. La recherche teste l’identité de l’objet stocké, ce qui traite aussi les temps égaux.

## Vérifications

- Simulation des extraits Python avec les données du sujet pour le parcours Web, les popularités, les opérations sur les objets et les deux arbres.
- Vérification des routes et des coûts par énumération des chemins sans répétition de routeur, à partir des liaisons relevées sur le PDF.
- Exécution des quatre requêtes proposées sur une base SQLite de test en mémoire, avec les clés étrangères activées. L’insertion échoue avec une ville manquante ou mal nommée et réussit après enregistrement des références exactes.
- Contrôle des titres, de l’ordre et du nombre de solutions, des indications, des blocs LaTeX et de l’encodage. Le guidé dépasse 2,6 fois la taille du brut en octets.
