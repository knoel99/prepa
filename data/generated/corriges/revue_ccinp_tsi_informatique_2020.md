# CCINP TSI — Informatique 2020 · Revue du corrigé

## Résumé

Les deux corrigés couvrent **Q1 à Q24** dans l’ordre du sujet *Autour du séquençage du génome* (TSI5IN). La rédaction s’appuie sur la lecture intégrale de `data/sources/annales/ccinp_tsi_informatique_2020/sujet.txt`, y compris l’annexe et les douze pages du document réponse. Le PDF du même répertoire a permis de contrôler les exposants, les tableaux et les programmes à compléter.

Il s’agit d’une rédaction originale. Aucune copie antérieure n’a servi de base à la correction. Le tableau évalue l’incidence des difficultés de l’énoncé ou de sa transcription sur les réponses. Les deux erreurs de syntaxe du DR6 font partie de l’exercice.

## Points examinés

| Question | Problème ou risque | Gravité | Correction retenue |
|---|---|---|---|
| Q2 | La borne droite de `randint` dépend de la bibliothèque. | Majeure | Import explicite depuis `numpy.random` et tirage `randint(1, 5)` conformément à l’annexe. |
| Q3 et Q4 | La chaîne vide fait sortir de la boucle mais rend le calcul des pourcentages impossible. | Mineure | Domaine précisé et division par zéro signalée. Le variant `i + 1` atteint zéro lors de la sortie. |
| Q5 à Q7 | Les puissances de dix sont aplaties dans le texte. Une complexité asymptotique ne fixe pas un temps d’exécution exact. | Majeure | Les données vérifiées page 3 sont $3\times10^9$ caractères et $10^{12}$ opérations par seconde. Le modèle compte une opération par comparaison dans le pire cas. Les 60 millions de blocs disjoints conduisent à environ 104 jours. |
| Q8 à Q10 | La définition exclut le mot entier, sans préciser le statut du mot vide. | Mineure | Énumération des mots propres non vides et mention de la convention complémentaire. La table contient des longueurs, avec 0 en l’absence de bord non vide. |
| Q11 | Le DR6 emploie `=` au lieu de `==` ligne 6 et omet les deux-points ligne 10. La borne `m` de la ligne 5 n’est pas définie dans la fonction. | Majeure | Correction des deux fautes de syntaxe. Remplacement de `m` par `len(M)` pour éviter une erreur de nom à l’exécution. Numérotation des lignes conservée. |
| Q12 et Q13 | Un repli peut être confondu avec une avancée dans le texte ou le motif. | Majeure | Au troisième tour du DR6, `i` reste à 3, `j` revient à 0 et `F` reste `[0, 0, 1]`. Les groupes de lignes du DR7 sont commentés séparément. |
| Q16 | Le type de retour de la dichotomie n’est pas imposé. | Mineure | La fonction renvoie un indice en cas de succès et `-1` sinon. Le coût logarithmique concerne la recherche sur une liste déjà triée. |
| Q17 à Q20 | Les chiffres du hachage commencent à 0 et la liste des coefficients commence par la plus haute puissance. | Majeure | Vérification des restes 8, 6 et 8. Le dernier coefficient est le terme constant. Le guidé distingue les opérations arithmétiques de Hörner des copies de listes imposées par le DR11. |
| Q21 | Les lignes intermédiaires du tableau 2 manquent. | Majeure | Deux travaux visibles le 1er mars. Le résultat complet de `COUNT(*)` est un entier au moins égal à 2. |
| Q22 et Q23 | La projection SQL peut conserver des doublons. L’espèce et les critères de sélection appartiennent à deux tables différentes. | Majeure | Emploi de `DISTINCT` et, en Q23, jointure sur `ADN` avant sélection de l’espèce. |
| Q24 | Deux codes de travail peuvent concerner le même employé et le même échantillon. | Majeure | Regroupement par employé avec `COUNT(DISTINCT "ADN")`. Les codes `B` et `AGZ` illustrent la différence avec `COUNT(*)`. |

## Vérifications effectuées

- **Python.** Les huit blocs des deux versions ont été exécutés en mémoire. Les bornes du tirage, la correspondance entre chiffres et lettres et les pourcentages du DR3 ont été contrôlés.
- **Recherche.** Comparaison avec `str.find` pour 64 897 couples de mots sur deux lettres, de longueurs maximales 6 pour le motif et 8 pour le texte. Le programme KMP du DR7 a été vérifié sur les motifs non vides. Les six états de Q12 ont été relevés à l’exécution.
- **Tri et calcul.** Contrôle du tri et de la dichotomie sur 3 280 listes de nombres, y compris la liste vide et des listes avec répétitions. Le tri a aussi été testé sur une liste de chaînes. Chacune des trois fonctions d’évaluation a été vérifiée sur 5 460 couples formés d’une liste de coefficients et d’un point d’évaluation.
- **SQL.** Exécution des quatre requêtes avec SQLite en mémoire. Les lignes du tableau 2 ont servi au contrôle des décomptes. Des lignes de test distinctes ont permis de vérifier la jointure, les filtres et l’élimination des doublons. Aucune donnée de test ne complète les tableaux dans les réponses.
- **Forme.** Chaque version contient 24 titres de question et 24 solutions. Le guidé comporte 34 indications, avec au moins une indication avant chaque solution. Les blocs de code sont identiques d’une version à l’autre. Les formules ont été contrôlées avec KaTeX.

## Incertitudes et limites

Aucune figure illisible ne conditionne une réponse. Les limites viennent des données disponibles. Le tableau 2 est un extrait et le tableau 1 ne montre pas l’espèce associée à l’identifiant 2028. On peut écrire la requête de Q23 sans attribuer de nom à cette espèce.

En Q24, `Employé` désigne le responsable de l’obtention de la séquence. Le nombre d’échantillons traités par ce responsable est calculable. L’identité de la personne ayant effectué le prélèvement physique n’est pas enregistrée dans les deux tables fournies.
