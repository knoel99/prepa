# Bac général Terminale — NSI (spécialité) — jour 2 2024 · Revue du corrigé

## Périmètre de la relecture

La relecture porte sur la transcription `sujet.txt` de l’épreuve 24-NSIJ2ME1, pages 1 à 15, annexe comprise, et sur les deux corrigés rédigés à partir de cette source. La couverture suit les trois numérotations du sujet, soit 9, 10 et 13 questions.

## Limites de la transcription

- **Exercice 1, page 2.** La transcription omet la description graphique des relations et les soulignements des clés. Les tableaux de la page 3 donnent les attributs et les données, et le texte de la page 2 précise les deux références. La Q1 se résout par la contrainte d’unicité et les requêtes suivantes s’appuient sur ces données et ces références.
- **Exercice 3, figure 1, page 11.** La transcription donne la légende et omet le dessin. Le dictionnaire `domaine` fournit les voisins et les longueurs des arêtes. Les réponses de la partie B sont déduites de ce dictionnaire, notamment par énumération des chemins simples et addition de leurs poids pour la Q12. Les temps de parcours de la Q13 restent à estimer sur le terrain.

## Incohérences et choix de correction

| Repère | Constat et gravité | Traitement |
| --- | --- | --- |
| Exercice 2, introduction | Erreur mineure dans l’exemple introductif. Les marchandises 2 et 3 totalisent 350 € et 30 L. | La comparaison décrite porte sur la marchandise 3 à 250 € et sur l’ensemble des marchandises 1 et 2 à 200 €, chacun occupant 20 L. Les questions utilisent ensuite leurs propres données. |
| Exercice 2, Q1 | Erreur mineure d’annotation. Le gabarit donne `'Marchandise'` comme type de retour de `__init__`. | L’appel à la classe produit l’instance. Les deux corrigés annotent `__init__` avec `None`, conformément au rôle de cette méthode en Python. |
| Exercice 2, Q10 | Inversion mineure des numéros d’option entre la description et le code à trous. | Les deux corrigés suivent le code à trous. `option1` exclut la marchandise courante et `option2` l’inclut. |
| Exercice 3, Q1 | Précision de type. Les longueurs de l’annexe comprennent des flottants et le littéral entier `3`. | Les deux types sont mentionnés puisque `__init__` conserve le type de son argument. |
| Exercice 3, Q5 | Ambiguïté mineure sur l’ordre des paramètres. La description énumère d’abord la couleur. L’exemple fournit d’abord la liste. | La signature proposée suit l’exemple, `pistes_de_couleur(lst, couleur)`. |
| Exercice 3, Q6 | Incohérence à la borne. Le texte présente un seuil inclusif pour le besoin du skieur et un seuil strict dans la spécification de la fonction. | La fonction suit la spécification stricte. Elle arrondit le total au dixième avant le test, à la précision des longueurs de l’annexe. Cela préserve la réponse `False` pour un total exact de 21,1 km. |
| Exercice 3, Q6 | Coquille qui modifie le résultat du premier exemple. Il utilise `'Chateau enneigé'`, nom donné avec un accent dans l’annexe. | L’appel écrit dans le sujet totalise 14,8 km et donne `False`. L’appel avec le nom de l’annexe totalise 25,5 km et donne `True`. Le deuxième exemple donne `False` pour 15,3 km. |
| Exercice 3, Q11 | Défaut majeur du gabarit pour des recherches successives. L’argument par défaut `lst_chemins = []` cumule les résultats et l’appel récursif omet de transmettre l’accumulateur. | La version corrigée initialise une liste par recherche et la propage dans les appels récursifs. Le filtre vérifie les deux extrémités et l’unicité des chemins. Lorsque le départ et l’arrivée coïncident, la liste contient le seul chemin d’un sommet. |
| Exercice 3, Q12 | Cas limite. Le gabarit suppose qu’un premier chemin est disponible. | La version complète renvoie la liste vide si les sommets sont distincts et qu’aucun chemin ne les relie. |

## Vérifications

- Les requêtes SQL ont été vérifiées en mémoire sur les six lignes de chaque table. La Q3 conserve les deux occurrences de 1986 et l’année initiale de *Wishmaster*. La suppression respecte les références, et la requête de la Q5 est vide sur l’extrait.
- Les extraits Python ont été vérifiés sur les données de l’énoncé et aux bornes utiles, notamment le volume strictement positif, les seuils des couleurs et le total de 21,1 km. Pour 100 L, le chargement glouton donne 200 € et la recherche récursive donne 250 €.
- La recherche sur le dictionnaire donne 58 chemins simples de D à A. Le plus court est **D → C → B → F → G → A**, de 20,2 km. Deux appels successifs donnent le même ensemble de chemins.
- Le format des deux versions a été contrôlé, y compris les 32 titres de question et leurs solutions, les indications du guidé, l’encodage et les blocs mathématiques.
