# ENS MP-PC — Informatique 2005 · Revue

## Source et périmètre

Le fichier local `sujet.txt` a été lu intégralement. Ses six caractères sont des sauts de page. La rédaction et la relecture s’appuient sur les six pages du PDF numérisé dans le même répertoire, de la couverture à Q3.6. Les deux pseudo-programmes de la figure 1, absents de l’extraction, sont lisibles sur la page 3 du PDF. Leurs traitements, leurs traces et leurs coûts ont été vérifiés à partir de cette lecture.

Les deux versions couvrent les onze questions officielles, de Q1.1 à Q3.6, ainsi que tous leurs sous-items. Les intitulés de partie et la numérotation décimale suivent le PDF. Le pseudo-code respecte la représentation des mots par tableaux indexés à partir de 0 et contenant la longueur en case 0.

## Points contrôlés

| Questions | Point de vigilance | Traitement retenu |
| --- | --- | --- |
| Q1.1 à Q1.3 | Un tri de mots de longueurs variables doit gérer le cas du préfixe et préserver les égalités lors de chaque passe. | Vérification des traces, de la stabilité, de la sentinelle strictement inférieure à l’alphabet et du décompte des occurrences. Les primitives de listes sont unitaires dans le modèle du sujet. |
| Q2.1 | La dernière paire de chaque préfixe d’ordre 2 se lit cycliquement. | La paire de fermeture devient interne au passage au bloc suivant. Le test par rang roulant donne son coût dans le modèle à indices entiers unitaires. |
| Q2.2 | La fenêtre initiale $0^n$ n’a pas été choisie par la règle gloutonne. | Le cas initial est traité explicitement dans la récurrence. La marche fermée garantit ensuite l’égalité du nombre d’entrées et de sorties utilisées. |
| Q3.2 à Q3.5 | Un décalage circulaire et une période linéaire exigent des arguments différents. Un suffixe peut aussi être préfixe. | La racine est caractérisée par le premier décalage positif qui fixe le mot. Le cas suffixe-préfixe est traité dans le critère des primaires, la factorisation et l’unicité du primaire d’une extension. |
| Q3.6.3–4 | L’énumération des colliers, l’ordre des racines, le raccordement des circuits et la minimalité après changement de coupure demandent chacun une justification. | L’ordre des extensions est prouvé. Un arbre de raccordement donne la concaténation, et la fermeture prématurée d’un parcours concurrent exclut un premier écart favorable après le préfixe commun de zéros. |

## Conventions et limites

- L’extraction texte seule ne donne accès ni à l’énoncé ni à la figure. Le scan local permet de résoudre toutes les questions, figure 1 comprise.
- Pour $n=1$, les contextes de longueur $n-1$ sont vides. Pour $k=1$ et $n>2$, le préfixe de longueur $n-1$ mentionné dans la définition dépasse la longueur de l’unique cycle. On applique la lecture cyclique annoncée par le sujet, en répétant le mot $0$. Dans Q2.2.2(b), l’argument porte sur $1\le r\le n$, ce qui suffit à couvrir tous les mots de longueur $n$.
- Les bornes utilisant le codage en base $k$ comptent les opérations sur les indices comme unitaires. Le test par comparaison de fenêtres et le pseudo-programme suivant par parcours des fenêtres explicites donnent aussi des bornes indépendantes de ce codage.

## Vérifications locales

Les contrôles de structure ont porté sur les titres, les onze solutions dans chaque version, les indications placées avant chacune des solutions guidées, les délimiteurs des formules et l’encodage. Le guidé représente environ 1,39 fois le brut en mots comme en caractères.

Des vérifications exhaustives sur de petites tailles ont comparé l’algorithme de racine à la recherche directe, l’itération du successeur à l’énumération par extensions et les concaténations de primaires aux cycles gloutons. Pour les graphes comptant jusqu’à 27 arêtes et dont le cycle a au moins $n$ lettres, la minimalité a aussi été contrôlée par recherche du premier circuit complet en ordre lexicographique depuis $0^n$.
