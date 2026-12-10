# X MP — Informatique (option) 2006 · Revue du corrigé

## Périmètre

Rédaction originale à partir des six pages de la composition « Dictionnaires ». Les deux versions ont été relues sur les quinze questions, notamment sur les invariants de parcours, la conservation des mots lors des conversions et les coûts au pire. Le PDF local a servi à confirmer l'exposant de $n^5$ en Q11. [Énoncé en texte](../../../../sources/annales/x_mp_informatique-option_2006/sujet.txt) · [Énoncé en PDF](../../../../sources/annales/x_mp_informatique-option_2006/sujet.pdf)

## Points vérifiés

| Questions | Point contrôlé | Résultat de la relecture |
|---|---|---|
| Q1–Q2 | Sens de parcours et fin de ligne | La liste DG `[1; 2; 3]` donne `cba` suivi d'un saut de ligne. Le renversement fonctionne dans les deux sens et effectue un seul passage sur la liste. |
| Q3–Q6 | Nœud vide, feuille et préfixe terminal | La preuve porte sur les arbres finis avec des tableaux de $N+1$ cases. Le dictionnaire vide et le singleton du mot vide ont des représentations distinctes. La recherche et l'insertion vérifient la case 0 après la dernière lettre. |
| Q7–Q10 | Rôles des deux liens et ordre des frères | Le lien gauche prolonge le préfixe, le lien droit le conserve. Les algorithmes poursuivent le balayage des frères quelle que soit l'étiquette rencontrée. Un terminal peut lui-même avoir un frère droit. |
| Q11 | Dénombrement et modèle de coût | La racine et les feuilles terminales entrent dans $S$. La borne supérieure retire les répétitions forcées parmi les préfixes de longueur 1. Le coût tabulé d'insertion inclut l'initialisation des tableaux, et celui de la recherche binaire inclut les frères examinés. |
| Q12–Q13 | Préservation du dictionnaire | La conversion binaire supprime la racine logique et la conversion tabulée la reconstitue. Une étiquette 0 crée une feuille dans la case correspondante, y compris quand son nœud binaire a un frère droit. |
| Q14 | Sortie et lettres répétées | Les signatures du sujet conduisent à afficher les mots. Une fonction auxiliaire fournit aussi la liste pour couvrir le libellé « retourne la liste ». Un chemin est visité une fois et les compteurs sont rétablis au retour. Le mot vide est imprimé s'il appartient au dictionnaire. |
| Q15 | Fins de mots, séparations et complétude | Chaque transition à la racine suit un mot non vide. L'exclusion des facteurs vides rend l'énumération finie. L'entrée vide donne une ligne pour la décomposition vide. Pour le chevalet `aa` et le dictionnaire contenant le mot vide, `a` et `aa`, le déroulement donne `a a` et `aa` une fois chacun. |

## Limites de l'extraction et conventions

- **Tries des parties II et III (pages 2 à 4).** Le texte extrait disperse les étiquettes et perd les liaisons des dessins. La liste des mots de l'exemple et les règles de codage restent lisibles. Les réponses utilisent ces règles et se déduisent du texte. L'ordre graphique des branches n'a pas été reconstitué.
- **Q14 et Q15.** Les conventions d'affichage de la Q14 et de décomposition de la Q15 sont explicitées dans les deux versions. Pour la Q15, l'ordre des mots fait partie de la sortie et un mot peut être repris tant que ses lettres restent disponibles.

## Contrôles de livraison

Les deux corrigés reprennent les six parties de l'énoncé et les quinze solutions dans le même ordre, avec les mêmes programmes. Le guidé ajoute des indications avant chaque solution et des rappels de cours. Les programmes Caml Light ont été vérifiés par relecture et déroulement manuel. Les contrôles de texte couvrent les en-têtes, le décompte des questions, les délimiteurs mathématiques, l'absence de caractères de contrôle parasites et le seuil de longueur du guidé.
