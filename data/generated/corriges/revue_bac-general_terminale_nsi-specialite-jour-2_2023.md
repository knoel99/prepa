# Bac général Terminale — NSI (spécialité) — jour 2 2023 · Revue

## Périmètre

Relecture des deux corrigés à partir des dix pages de `sujet.txt` (23-NSIJ2ME1). Le PDF du même dossier a servi à vérifier les figures et le soulignement des clés. Les deux versions traitent les 17 questions numérotées et toutes leurs sous-questions.

## Limites de l’extraction texte

| Repère | Limite et traitement |
| --- | --- |
| Exercice 1, Q1 et Q2 | La table de A permet de retrouver ses quatre voisins directs, B, D, F et G. Les autres liaisons sont visibles dans la figure 2 du PDF local, p. 2. À partir de ce graphe, les coûts ont été recalculés par couches et les deux chemins minimaux de F à H ont été vérifiés. |
| Exercice 1, Q3 | La table textuelle de Z suffit pour déduire ses deux liaisons, vers C et H. Le dessin reprend le graphe complet de la figure 2. Le calcul des distances par les deux voisins vérifie la table de Z. |
| Exercice 1, Q4 | L’extraction donne le critère d’OSPF. Les liaisons et leurs poids ont été lus sur la figure 3 du PDF local, p. 3. Le chemin de coût 34 a été vérifié sur le graphe de cette figure. |
| Exercice 3, partie 1, Q1 à Q3 | Les identifiants apparaissent dans le texte. Les branches et la hauteur de l’arbre ont été vérifiées sur la figure de la p. 7 du PDF local. |

## Points de l’énoncé à expliciter

- **Exercice 2, Q3a — incohérence de schéma.** Dans le PDF, p. 4, `Equipe.id_vol` est seul souligné alors que plusieurs lignes partagent la même valeur. Une clé primaire sur cette seule colonne ferait échouer l’insertion du deuxième équipier. Les corrigés suivent les données et retiennent `(id_vol, id_astronaute)` comme clé composée pour identifier chaque affectation.
- **Exercice 3, partie 1, Q4 — terminaison de la recherche.** `sg()` et `sd()` sont spécifiées comme renvoyant `None` pour une branche absente. Les lignes complétées testent donc l’existence du sous-arbre avant l’appel récursif. Cela couvre la recherche infructueuse qui se termine sur une branche manquante.
- **Exercice 3, partie 2, Q8 — exemples de file.** Les exemples emploient `'super'`, qui est trop court pour le test de la Q7. Ils servent à vérifier l’enfilage et le retrait éventuel de la tête. La Q8 reçoit un mot fourni comme valide et la Q10 effectue les deux contrôles avant l’ajout.

## Vérifications

Les requêtes d’insertion, de sélection, de tri et de jointure ont été exécutées dans une base SQLite en mémoire reprenant les valeurs de l’énoncé. Les fonctions Python des deux versions ont été vérifiées sur des recherches fructueuses et infructueuses, les exemples de l’énoncé et des files de différentes tailles. Les contrôles ont porté sur les valeurs renvoyées et l’ordre des éléments après restauration ou mise à jour.
