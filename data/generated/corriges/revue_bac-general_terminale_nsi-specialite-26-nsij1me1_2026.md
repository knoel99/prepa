# Bac général Terminale — NSI (spécialité) — 26-NSIJ1ME1 2026 · Revue

## Périmètre

Relecture de la rédaction originale à partir des 16 pages de `sujet.txt`. Les 36 questions ont été vérifiées dans leur ordre d’origine, soit 10 pour l’exercice 1, 11 pour l’exercice 2 et 15 pour l’exercice 3. Les figures absentes de l’extraction ont été consultées dans `sujet.pdf`, conservé dans le même dossier source.

## Figures et limites de l’extraction

| Repère | Données relevées et utilisées |
|---|---|
| Exercice 1, figure 1, p. 2 | Le schéma précise que le site4 est raccordé à R2 et que l’accès à Internet passe par R5. En Q8, les débits donnés permettent de calculer le coût entre les routeurs du lycée, soit 1,075 sur le chemin retenu. Les liaisons site4–R2 et R5–Internet restent hors de ce calcul, faute de débits fournis. |
| Exercice 2, figure 1, p. 6 | Le plateau de Q2 et Q3 présente les lignes `001`, `001` et `110`. Leur lecture fournit l’entier 78. Le suivi des coups donne trois lignes `100`. |
| Exercice 2, figures 2 et 3, p. 6 et 8 | Les masques et la configuration 67 sont donnés sous forme de listes dans l’énoncé. Ils suffisent pour vérifier les huit voisins sans utiliser les dessins. |
| Exercice 3, figure 1, p. 11 | La racine a quatre enfants directs. Ce relevé donne un contre-exemple à la binarité en Q2. |
| Exercice 3, figure 2, p. 14 | Le schéma fournit `utilisateur.pseudo`, `email`, `nom` et `prenom`, ainsi que les références des affirmations et des réactions. Les noms et les clés de ce schéma ont été utilisés dans les réponses SQL. |

## Incohérence dans l’énoncé

**Exercice 3, Q12 — Erreur bloquante à l’exécution.** Le PDF et le texte présentent `rep.affirmation_repondue` et `aff.id_affirmation`, alors que le schéma définit `aff_repondue` et `id_aff`. Les deux corrigés donnent l’interprétation attendue et la condition de jointure corrigée. Le guidé fournit la requête complète.

## Hypothèses d’interprétation

- **Exercice 1, Q6 et Q9.** La trace RIP établit l’écart avec le trajet le plus court. L’indisponibilité du lien direct est une cause possible. Le chiffrement asymétrique est privilégié dans le cas où les correspondants démarrent sans secret partagé. La confidentialité repose alors sur l’authentification de leurs clés publiques.
- **Exercice 3, Q9.** L’adresse électronique est une clé primaire possible à condition que la plateforme impose sa présence et son unicité pour chaque compte.

## Vérifications

- **Exercice 1.** Les plages IPv4 ont été recalculées. En Q2, les 4 094 adresses utilisables incluent celle de la passerelle. Les coûts OSPF résultent de la formule de l’énoncé et le minimum a été vérifié en comparant les chemins simples entre R2 et R5.
- **Exercice 2.** Le code a été vérifié pour les 512 configurations. Les huit voisins de 67 concordent avec le dictionnaire illustré dans le sujet. Le parcours depuis 4 visite 128 configurations, dont aucune ne représente la victoire 511.
- **Exercice 3.** Les méthodes Python ont été vérifiées sur un arbre de test. Les requêtes ont été exécutées dans SQLite en mémoire, avec les clés étrangères activées. Le test confirme l’erreur de colonnes en Q12, l’incrément d’une unité en Q13 et la conservation des compteurs lors de la procédure de Q15.
- **Forme.** Chaque version contient 36 sections `#### Solution` et suit la numérotation par exercice. Le guidé propose au moins une indication avant chaque solution et dépasse le minimum de longueur demandé. Les blocs de formules et l’encodage UTF-8 ont été contrôlés.
