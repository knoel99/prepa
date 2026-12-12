# ENS MP — Informatique 2003 · Revue

## Source et périmètre

Le fichier `data/sources/annales/ens_mp_informatique_2003/sujet.txt` a été lu en entier. Il contient une notice de provenance, sans les questions. Son champ `lien_source` et sa description correspondent à l’entrée ENS MP-PC, Informatique, 2003 de `src/bellecopie/corpus/banques_donnees/ens_informatique_2003.py`. L’épreuve de mathématiques-informatique figure séparément dans ce registre.

La rédaction s’appuie sur la lecture intégrale des six pages numérisées de `data/sources/annales/ens_mp-pc_informatique_2003/sujet.pdf`. La garde ULC 314 confirme l’épreuve d’informatique de quatre heures et les groupes de MP concernés. Les deux corrigés suivent les quatre parties et leurs numérotations locales, avec 5, 5, 11 et 5 questions. Les trois alinéas de la partie 2, Q3, sont traités séparément dans la même solution.

Aucune figure du sujet ne reste illisible. L’arbre demandé en partie 3, Q1, est à construire. Sa représentation textuelle indique les intervalles des arêtes et les origines des feuilles. Aucun rapport de jury n’a été utilisé.

## Points de relecture et corrections

| Repère | Difficulté et incidence | Traitement retenu |
| --- | --- | --- |
| Partie 1, Q1 à Q4 | Erreur de borne déterminante pour les recherches. Les intervalles du préambule sont fermés, alors que deux définitions page 3 attribuent une longueur trop petite d’une unité aux facteurs extraits. | En Q1, le dernier paramètre donne bien un décalage. Un motif de longueur $m$ finit en $i+m-1$ et son dernier départ est $n-m+1$. La Q2 présente aussi le résultat littéral. Même correction pour le facteur commun de Q4. |
| Partie 1, Q5 et partie 4, Q3 | Changement de sens du troisième entier du triplet. Le confondre avec une longueur peut faire disparaître le branchement à démontrer. | Pour un facteur non vide de longueur $t$, le dernier décalage vaut $t-1$. Dans `abab`, le triplet $(1,3,1)$ de la partie 1 désigne `ab`. Garder une seule lettre donnerait `a`, toujours suivi de `b`, sans divergence à droite. |
| Partie 2, Q2 | Le premier désaccord manque si le suffixe concorde jusqu’au bout. | Donner à l’indice relatif d’arrêt la valeur $n-k+2$ et ne lire aucune lettre à ce rang. |
| Partie 2, Q3c et Q4 | Erreur déterminante dans la définition de l’indice d’arrêt. La variable de l’ensemble n’est pas celle des comparaisons, le premier rang indiqué est encore connu et la valeur de fin ne permet pas de compter la dernière lettre. | Commencer après le bord droit. Comparer la position $r$ au rang relatif $r-k+1$. Prendre $n+1$ si le suffixe est épuisé. À bord droit égal, conserver le premier départ. L’exemple `aaaaa` et `aabaa` du guidé montre pourquoi les seuls $j$ et $k$ ne suffisent pas. |
| Partie 3, Q1 à Q3 | Le type du nœud renvoyé par `trouve` et l’unicité littérale de la position sont incompatibles avec certains chemins. | Admettre les feuilles, indispensables au cas 1. Attribuer la dernière lettre à l’arête qui la porte et traiter le mot vide à la racine. Le contre-exemple sur `s` utilise deux nœuds internes de l’arbre calculé. |
| Partie 3, Q7 | Les boucles initiales ont déjà un nombre quadratique d’itérations. | Distinguer les stades visités et les opérations. Les deux règles d’arrêt réduisent le nombre de stades utiles à un ordre linéaire et permettent une borne quadratique en opérations avec la recherche initiale. |
| Partie 3, Q8 à Q10 et partie 4, Q3 | La définition de la page 4 s’arrête avant l’arête entrante. Les liens suffixes utilisent le mot lu jusqu’au branchement. | Réserver $W(v)$ au mot complet du sommet. Dans la dernière partie, deux fils du branchement ont bien la même étiquette au sens de la page 4. |
| Partie 3, Q9 et Q10 | La preuve par injection suppose explicites les images des ancêtres. Une descente ne coûte pas nécessairement un temps constant. | En début de stade, le seul lien éventuellement en attente provient d’un mot plus long que le mot actif. Le lien du sommet de départ et ceux de ses ancêtres sont utilisables. Le test d’extension est constant et les sauts sont comptés sur l’ensemble de la construction. |
| Partie 4, Q1 à Q5 | Les bornes de temps dépendent de la sortie. | Renvoyer les suffixes par leurs origines et les facteurs par leurs bornes. Distinguer le coût d’indexation du coût par motif. La borne linéaire sur les répétitions concerne les mots distincts. Le guidé donne une famille où leurs triplets témoins sont en nombre quadratique. |

## Vérifications effectuées

- **Exemples du sujet.** La table de `aabcaabdaaabc` a été recalculée par comparaison directe de chaque suffixe avec le préfixe. La simulation des insertions sur `mississipi`, avec un seul `p`, donne les neuf feuilles représentées et les quatre scissions de l’étape 9. Le suffixe de départ 10 aboutit avant ajout du marqueur au sommet de mot `i`.
- **Algorithmes.** Des simulations en mémoire ont porté sur les 8 191 mots binaires de longueur 0 à 12. Les trois tableaux de la partie 2 coïncident avec le calcul direct. Les triplets du balayage par distance coïncident avec l’énumération exhaustive. Les mots distincts obtenus coïncident également avec ceux sélectionnés par diversité des contextes gauche et droit.
- **Arbre.** Sur les mêmes mots, la double boucle avec lecture depuis la racine et la construction par position active et liens suffixes ont fourni les mêmes arêtes ordonnées, avec les mêmes bornes et origines de feuilles. Ces essais complètent les preuves de correction et de complexité.
- **Forme.** Les en-têtes, l’ordre des questions, les 26 solutions de chaque fichier, les indications du guidé et sa taille relative ont été contrôlés. Les expressions mathématiques ont été vérifiées avec KaTeX en local, ainsi que l’appariement des délimiteurs, la séparation des relations et l’absence de caractères de contrôle hors sauts de ligne.
