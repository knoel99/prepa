# Revue — Mines-Ponts MP-PC-PSI — Informatique commune 2025

**Périmètre.** Rédaction originale à partir du texte extrait fourni, sans copie antérieure à corriger et sans rapport de jury. Les 24 questions sont traitées dans les deux versions.

| Emplacement | Point de lecture ou limite | Traitement retenu |
|---|---|---|
| Q2 | Le sujet ne précise pas si les navires sans conteneur doivent apparaître. | La requête donne un résultat pour chaque navire, y compris un compte nul ; la valeur sentinelle `0` n’est pas une attribution. |
| Q5, Q15 | Les arêtes des figures ne sont pas rendues dans le texte extrait. | En figure 1, l’ordre des feuilles et la convention gauche/droite suffisent pour retrouver les deux chemins. En figure 2, la définition des trois clés et le constructeur donnent entièrement la structure. Aucune réponse ne nécessite de supposer une arête supplémentaire. |
| Q6 | Le coût par feuille dépend de la représentation. | Distinction entre le parcours avec cumuls, exponentiel en $2^n$, et la réévaluation explicite d’un vecteur de longueur $n$ à chaque feuille. |
| Q8 | La condition écrite avec `Lqi[Li[j]]` mélange rapports initiaux et liste déjà triée. | Le code trie en parallèle le rapport et l’indice : après le tri, `Lqi[j]` est le rapport de l’objet `Li[j]`. Ce sont les rapports **d’origine** lus dans l’ordre `Li` qui sont décroissants. |
| Q12–Q14 | La récurrence typographiée ne précise pas le cas où la capacité est insuffisante. | Le programme fourni lève l’ambiguïté par son `else` : si l’objet ne tient pas, on recopie la ligne précédente sans consulter de colonne négative. La trace de Q14 reprend l’exemple de Q12. |
| Q16–Q17 | Le test utilise un majorant de profit et ne recherche qu’une amélioration stricte. | L’ajout fictif de tous les objets suppose les profits non négatifs. `Sol` doit être initialisée avec la solution gloutonne, y compris lorsque celle-ci ne sera jamais améliorée. |
| Q18–Q20 | La ligne `global` du sujet écrit `PbestOffAll`, avec un `f` supplémentaire. | Correction explicite en `PbestOfAll`. Sans elle, la lecture du record avant son affectation locale échouerait. |
| Q7–Q10, Q22 | L’introduction parle d’entiers, mais les formules de rapport et de probabilité nécessitent des hypothèses de domaine. | Les poids sont pris strictement positifs pour les divisions ; la normalisation ACO suppose une somme de poids de tirage positive. Aucun comportement de remplacement n’est inventé pour une loi non définie. |
| Q24 | Un seul résultat est affiché par réglage, les traces sont tronquées, et le périmètre du chronométrage de la construction de l’arbre n’est pas précisé. | Les comparaisons portent sur les temps et profits affichés. Aucune fréquence de succès ni liste complète de traces n’est extrapolée. L’élagage du parcours n’efface pas le coût d’une éventuelle matérialisation préalable de tout l’arbre. |

**Compteurs de relecture du corrigé** — les coquilles de l’énoncé signalées ci-dessus ne sont pas comptées comme des erreurs d’une copie source.

- erreurs_majeures: 0
- erreurs_mineures: 0
- questions_non_traitees_source: 0
